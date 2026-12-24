#!/usr/bin/env python3
"""Recherche dans les décès INSEE (depuis 1970) via l'API matchID."""

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://deces.matchid.io/deces/api/v1/search"


def premier(valeur):
    if isinstance(valeur, list):
        return valeur[0] if valeur else ""
    return valeur or ""


def date_fr(brute):
    if not brute or len(brute) != 8:
        return brute or "?"
    annee, mois, jour = brute[:4], brute[4:6], brute[6:]
    return "/".join("??" if p == "00" else p for p in (jour, mois)) + "/" + annee


def lieu(evenement):
    place = evenement.get("location") or {}
    ville = premier(place.get("city"))
    precision = place.get("departmentCode") or premier(place.get("country"))
    if not ville:
        return precision or "lieu inconnu"
    return f"{ville} ({precision})" if precision else ville


def formater(personne):
    nom = personne.get("name") or {}
    prenoms = nom.get("first") or []
    if isinstance(prenoms, str):
        prenoms = [prenoms]
    naissance = personne.get("birth") or {}
    deces = personne.get("death") or {}
    lignes = [
        f"{' '.join(prenoms)} {premier(nom.get('last')).upper()}".strip(),
        f"  né(e)    : {date_fr(naissance.get('date'))} à {lieu(naissance)}",
        f"  décédé(e): {date_fr(deces.get('date'))} à {lieu(deces)}",
    ]
    if deces.get("certificateId"):
        lignes.append(f"  acte n°  : {deces['certificateId']}")
    lignes.append(f"  score    : {personne.get('score', '?')} (fichier {personne.get('source', '?')})")
    return "\n".join(lignes)


def chercher(params):
    requete = urllib.request.Request(
        f"{API}?{urllib.parse.urlencode(params)}",
        headers={"User-Agent": "agent-local", "Accept": "application/json"},
    )
    with urllib.request.urlopen(requete, timeout=30) as reponse:
        return json.load(reponse)["response"]


def main():
    analyse = argparse.ArgumentParser(description=__doc__)
    analyse.add_argument("nom")
    analyse.add_argument("prenom", nargs="?")
    analyse.add_argument("--naissance", help="AAAA ou JJ/MM/AAAA")
    analyse.add_argument("--commune", help="commune de naissance")
    analyse.add_argument("--departement", help="département de naissance")
    analyse.add_argument("--deces", help="AAAA ou JJ/MM/AAAA")
    analyse.add_argument("--taille", type=int, default=10, help="résultats par page (défaut 10)")
    analyse.add_argument("--page", type=int, default=1)
    analyse.add_argument("--json", action="store_true", help="réponse brute")
    args = analyse.parse_args()

    def periode(valeur):
        if valeur and len(valeur) == 4 and valeur.isdigit():
            return f"01/01/{valeur}-31/12/{valeur}"
        return valeur

    params = {
        "lastName": args.nom,
        "firstName": args.prenom,
        "birthDate": periode(args.naissance),
        "birthCity": args.commune,
        "birthDepartment": args.departement,
        "deathDate": periode(args.deces),
        "size": max(1, min(args.taille, 100)),
        "page": max(1, args.page),
    }
    try:
        resultat = chercher({k: v for k, v in params.items() if v})
    except urllib.error.HTTPError as erreur:
        sys.exit(f"Le service a répondu {erreur.code}. Ne pas insister ; réessayer plus tard.")
    except (urllib.error.URLError, TimeoutError) as erreur:
        sys.exit(f"Service injoignable : {erreur}")
    except (ValueError, KeyError):
        sys.exit("Réponse inattendue du service.")

    if args.json:
        print(json.dumps(resultat, ensure_ascii=False, indent=2))
        return
    personnes = resultat.get("persons") or []
    if not personnes:
        print("Aucun résultat. INSEE ne couvre que les décès depuis 1970 ; essayer d'autres orthographes.")
        return
    print(f"{resultat.get('total', len(personnes))} résultat(s), page {args.page}\n")
    print("\n\n".join(formater(p) for p in personnes))
    print("\nUn résultat n'est pas une preuve de parenté : vérifier par l'acte.")


if __name__ == "__main__":
    main()
