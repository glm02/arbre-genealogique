#!/usr/bin/env python3
"""Liste ce qui manque ou reste à prouver dans un arbre JSON, du plus proche au plus lointain."""

import argparse
import json
import sys

ROLES = (("pere", "père inconnu", "statut_pere"), ("mere", "mère inconnue", "statut_mere"))


def generations(personnes, racines):
    niveaux = {}
    file = [(cle, 0) for cle in racines]
    while file:
        cle, niveau = file.pop(0)
        if cle in niveaux or cle not in personnes:
            continue
        niveaux[cle] = niveau
        for champ, _, _ in ROLES:
            if personnes[cle].get(champ):
                file.append((str(personnes[cle][champ]), niveau + 1))
    return niveaux


def nom(personne):
    if personne.get("vivant"):
        return "personne vivante"
    return f"{personne.get('prenoms', '')} {personne.get('nom', '')}".strip() or "inconnu(e)"


def trous(donnees):
    personnes = {str(p["id"]): p for p in donnees.get("personnes", [])}
    parents = {str(p[c]) for p in personnes.values() for c, _, _ in ROLES if p.get(c)}
    racines = [str(c) for c in donnees.get("racines", [])] or [c for c in personnes if c not in parents]
    resultat = []
    for cle, niveau in sorted(generations(personnes, racines).items(), key=lambda x: x[1]):
        personne = personnes[cle]
        if personne.get("vivant"):
            continue
        for champ, role, statut in ROLES:
            parent = str(personne.get(champ) or "")
            if not parent:
                resultat.append((niveau, nom(personne), role, "naissance ou mariage de cette personne"))
            elif parent in personnes and personne.get(statut) != "prouve":
                resultat.append(
                    (niveau, nom(personne), f"lien avec {role.split()[0]} non prouvé ({nom(personnes[parent])})",
                     "un acte qui nomme les deux")
                )
        naissance = personne.get("naissance") or {}
        if not naissance.get("date") or not naissance.get("lieu"):
            resultat.append((niveau, nom(personne), "naissance incomplète", "décès, mariage ou recensement"))
    return resultat


def main():
    analyse = argparse.ArgumentParser(description=__doc__)
    analyse.add_argument("donnees", help="fichier JSON, même format que arbre_html.py")
    analyse.add_argument("--max", type=int, default=0, help="nombre de lignes (0 : tout)")
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            liste = trous(json.load(fichier))
    except (OSError, ValueError, KeyError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    if not liste:
        print("Aucun trou repéré.")
        return
    for niveau, qui, manque, piste in liste[: args.max or None]:
        print(f"- [génération {niveau}] {qui} : {manque}. Chercher : {piste}.")


if __name__ == "__main__":
    main()
