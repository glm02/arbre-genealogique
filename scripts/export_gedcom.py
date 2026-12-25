#!/usr/bin/env python3
"""Exporte un arbre.json en GEDCOM 5.5.1, lisible par Gramps et les autres logiciels."""

import argparse
import json
import re
import sys

MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
GED = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
STATUTS = {"prouve": "prouvé", "a_confirmer": "à confirmer", "hypothese": "hypothèse"}


def date(texte):
    brut = str(texte).strip()
    prefixe, reste = "", brut.lower()
    for mot, code in (("vers ", "ABT "), ("avant ", "BEF "), ("après ", "AFT ")):
        if reste.startswith(mot):
            prefixe, reste = code, reste[len(mot):]
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", reste):
        if 1 <= int(m[2]) <= 12:
            return f"{prefixe}{int(m[1])} {GED[int(m[2]) - 1]} {m[3]}"
    if m := re.fullmatch(r"(?:(\d{1,2})(?:er)? )?(?:(\w+) )?(\d{4})", reste):
        jour, mois, annee = m.groups()
        if mois is None and jour is None:
            return prefixe + annee
        if mois in MOIS:
            return prefixe + " ".join(x for x in (jour, GED[MOIS.index(mois)], annee) if x)
    return f"({brut})"


def evenement(balise, donnee, niveau=1):
    if not donnee or not (donnee.get("date") or donnee.get("lieu")):
        return []
    lignes = [f"{niveau} {balise}"]
    if donnee.get("date"):
        lignes.append(f"{niveau + 1} DATE {date(donnee['date'])}")
    if donnee.get("lieu"):
        lignes.append(f"{niveau + 1} PLAC {donnee['lieu']}")
    return lignes


def note(texte, niveau=1):
    premiere, *suite = str(texte).splitlines() or [""]
    return [f"{niveau} NOTE {premiere}"] + [f"{niveau + 1} CONT {x}" for x in suite]


def gedcom(donnees, inclure_vivants=False):
    personnes = {str(p["id"]): p for p in donnees.get("personnes", [])}
    xref = {cle: f"@I{n}@" for n, cle in enumerate(personnes, 1)}
    familles, sexes = {}, {}
    for cle, p in personnes.items():
        couple = tuple(str(p.get(c) or "") if str(p.get(c) or "") in personnes else "" for c in ("pere", "mere"))
        for parent, sexe in zip(couple, "MF"):
            if parent:
                sexes[parent] = sexe
        if any(couple):
            familles.setdefault(couple, {"enfants": [], "mariage": None})["enfants"].append(cle)
    for cle, p in personnes.items():
        for union in p.get("mariages") or []:
            avec = str(union.get("avec") or "")
            if avec not in personnes:
                continue
            couple = next((c for c in familles if set(c) == {cle, avec}), None)
            if couple is None:
                couple = (avec, cle) if sexes.get(cle) == "F" else (cle, avec)
                familles[couple] = {"enfants": [], "mariage": None}
            familles[couple]["mariage"] = union

    lignes = ["0 HEAD", "1 SOUR arbre-genealogique", "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED",
              "1 CHAR UTF-8", "1 SUBM @S1@", "0 @S1@ SUBM", "1 NAME Famille"]
    for cle, p in personnes.items():
        masquee = bool(p.get("vivant")) and not inclure_vivants
        lignes.append(f"0 {xref[cle]} INDI")
        lignes.append("1 NAME Personne /vivante/" if masquee
                      else f"1 NAME {p.get('prenoms', '')} /{p.get('nom', '')}/")
        sexe = p.get("sexe") or sexes.get(cle)
        if sexe in ("M", "F"):
            lignes.append(f"1 SEX {sexe}")
        if not masquee:
            lignes += evenement("BIRT", p.get("naissance")) + evenement("DEAT", p.get("deces"))
            lignes += note(f"Fiabilité : {STATUTS.get(p.get('statut'), 'hypothèse')}")
            if p.get("note"):
                lignes += note(p["note"])
            for s in p.get("sources") or []:
                lignes += note(" · ".join(str(s[c]) for c in ("libelle", "detail", "url") if s.get(c)))
        for n, (couple, famille) in enumerate(familles.items(), 1):
            if cle in couple:
                lignes.append(f"1 FAMS @F{n}@")
            if cle in famille["enfants"]:
                lignes.append(f"1 FAMC @F{n}@")
    for n, (couple, famille) in enumerate(familles.items(), 1):
        lignes.append(f"0 @F{n}@ FAM")
        lignes += [f"1 {role} {xref[parent]}" for parent, role in zip(couple, ("HUSB", "WIFE")) if parent]
        lignes += [f"1 CHIL {xref[c]}" for c in famille["enfants"]]
        cache = not inclure_vivants and any(personnes[c].get("vivant") for c in couple if c)
        if not cache:
            lignes += evenement("MARR", famille["mariage"])
    return "\n".join(lignes + ["0 TRLR"]) + "\n"


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("arbre")
    args.add_argument("-o", "--sortie", default="arbre.ged")
    args.add_argument("--inclure-vivants", action="store_true", help="avec l'accord des personnes concernées")
    options = args.parse_args()
    with open(options.arbre, encoding="utf-8") as f:
        donnees = json.load(f)
    with open(options.sortie, "w", encoding="utf-8") as f:
        f.write(gedcom(donnees, options.inclure_vivants))
    print(f"{options.sortie} : {len(donnees.get('personnes', []))} personnes", file=sys.stderr)


if __name__ == "__main__":
    main()
