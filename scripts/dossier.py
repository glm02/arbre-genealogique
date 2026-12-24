#!/usr/bin/env python3
"""Range une recherche dans un dossier : une fiche par personne, les faits marquants et le journal."""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

from arbre_html import STATUTS

TYPES = {
    "militaire": "Anciens combattants et service militaire",
    "distinction": "Distinctions",
    "metier": "Métiers",
    "migration": "Voyages et déménagements",
    "autre": "Autres faits marquants",
}


def nom(personne):
    return f"{personne.get('prenoms', '')} {personne.get('nom', '')}".strip() or "Inconnu(e)"


def fichier_de(personne):
    brut = unicodedata.normalize("NFKD", f"{nom(personne)} {personne['id']}")
    return re.sub(r"[^a-z0-9]+", "-", brut.encode("ascii", "ignore").decode().lower()).strip("-") + ".md"


def evenement(donnee):
    donnee = donnee or {}
    return ", ".join(str(donnee[c]) for c in ("date", "lieu") if donnee.get(c)) or "inconnu"


def statut(element):
    return STATUTS.get(element.get("statut"), STATUTS["hypothese"])


def source(element):
    valeur = element.get("source") or {}
    if isinstance(valeur, str):
        return valeur
    return " ; ".join(str(valeur[c]) for c in ("libelle", "detail", "url") if valeur.get(c)) or "aucune source"


def fiche(personne, personnes):
    lignes = [f"# {nom(personne)}", "", f"Statut : {statut(personne)}", ""]
    for libelle, champ in (("Naissance", "naissance"), ("Décès", "deces")):
        lignes.append(f"- {libelle} : {evenement(personne.get(champ))}")
    for libelle, champ in (("Père", "pere"), ("Mère", "mere")):
        parent = personnes.get(str(personne.get(champ) or ""))
        if parent is None:
            lignes.append(f"- {libelle} : inconnu")
        elif parent.get("vivant"):
            lignes.append(f"- {libelle} : personne vivante")
        else:
            lien = STATUTS.get(personne.get(f"statut_{champ}"), STATUTS["hypothese"])
            lignes.append(f"- {libelle} : [{nom(parent)}]({fichier_de(parent)}) (lien {lien})")
    lignes += ["", "## Faits marquants", ""]
    for fait in personne.get("faits") or []:
        lignes.append(f"- {fait.get('texte', '')} ({statut(fait)}). Source : {source(fait)}")
    if not personne.get("faits"):
        lignes.append("Rien pour l'instant.")
    lignes += ["", "## Sources", ""]
    lignes += [f"- {source({'source': s})}" for s in personne.get("sources") or []] or ["Aucune."]
    return "\n".join(lignes) + "\n"


def marquants(personnes):
    lignes = ["# Faits marquants", ""]
    for cle, titre in TYPES.items():
        trouves = [
            f"- [{nom(p)}](personnes/{fichier_de(p)}) : {f.get('texte', '')} ({statut(f)})"
            for p in personnes.values()
            if not p.get("vivant")
            for f in p.get("faits") or []
            if (f.get("type") if f.get("type") in TYPES else "autre") == cle
        ]
        if trouves:
            lignes += [f"## {titre}", "", *trouves, ""]
    return "\n".join(lignes) + "\n"


def ranger(donnees, racine):
    personnes = {str(p["id"]): p for p in donnees.get("personnes", [])}
    for dossier in ("personnes", "actes", "rapports"):
        (racine / dossier).mkdir(parents=True, exist_ok=True)
    publiques = [p for p in personnes.values() if not p.get("vivant")]
    for personne in publiques:
        (racine / "personnes" / fichier_de(personne)).write_text(fiche(personne, personnes), encoding="utf-8")
    (racine / "faits-marquants.md").write_text(marquants(personnes), encoding="utf-8")
    journal = racine / "journal.md"
    if not journal.exists():
        journal.write_text(
            "# Journal de recherche\n\n| Date | Question | Source consultée | Résultat | Suite |\n"
            "| --- | --- | --- | --- | --- |\n",
            encoding="utf-8",
        )
    ignore = racine / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
    return len(publiques)


def main():
    analyse = argparse.ArgumentParser(description=__doc__)
    analyse.add_argument("donnees", help="fichier JSON, même format que arbre_html.py")
    analyse.add_argument("-o", "--sortie", default="ma-famille", help="dossier de recherche")
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            nombre = ranger(json.load(fichier), Path(args.sortie))
    except (OSError, ValueError, KeyError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    print(f"{args.sortie} : {nombre} fiche(s), personnes vivantes exclues")


if __name__ == "__main__":
    main()
