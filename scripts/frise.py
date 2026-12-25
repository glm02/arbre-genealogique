#!/usr/bin/env python3
"""Frise chronologique d'un arbre.json, avec les régimes et événements de l'Histoire de France."""

import argparse
import json
import re
import sys
from datetime import date
from html import escape

REGIMES = [(1610, 1643, "Louis XIII"), (1643, 1715, "Louis XIV"), (1715, 1774, "Louis XV"), (1774, 1792, "Louis XVI"),
           (1792, 1804, "Ire République"), (1804, 1814, "Napoléon Ier"), (1814, 1824, "Louis XVIII"),
           (1824, 1830, "Charles X"), (1830, 1848, "Louis-Philippe"), (1848, 1852, "IIe Rép."),
           (1852, 1870, "Napoléon III"), (1870, 1940, "IIIe République"), (1940, 1944, "Vichy"),
           (1944, 1958, "IVe Rép."), (1958, date.today().year, "Ve République")]
FAITS = [(1685, "Révocation de l'édit de Nantes"), (1709, "Grand Hiver et famine"), (1789, "Révolution française"),
         (1792, "L'état civil remplace les registres paroissiaux"), (1804, "Code civil"), (1815, "Waterloo"),
         (1832, "Épidémie de choléra"), (1848, "Abolition de l'esclavage, vote des hommes"),
         (1870, "Guerre contre la Prusse, puis la Commune"), (1882, "École obligatoire"),
         (1905, "Séparation des Églises et de l'État"), (1914, "Première Guerre mondiale"),
         (1936, "Congés payés"), (1939, "Seconde Guerre mondiale"), (1944, "Libération, vote des femmes"),
         (1968, "Mai 68"), (1981, "Abolition de la peine de mort"), (2002, "Passage à l'euro")]


def annee(personne, cle):
    trouve = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", str((personne.get(cle) or {}).get("date", "")))
    return int(trouve[1]) if trouve else None


def nom(personne):
    return f"{personne.get('prenoms', '')} {personne.get('nom', '')}".strip() or "Inconnu(e)"


def frise(donnees, inclure_vivants=False):
    lignes, sans_date = [], 0
    for p in donnees.get("personnes", []):
        if p.get("vivant") and not inclure_vivants:
            continue
        ne, mort = annee(p, "naissance"), annee(p, "deces")
        autres = [annee({"m": m}, "m") for m in p.get("mariages") or []]
        connues = [a for a in [ne, mort, *autres] if a]
        if not connues:
            sans_date += 1
            continue
        lignes.append((ne or min(connues), mort or max(connues), ne, mort, p))
    if not lignes:
        raise ValueError("aucune date dans ce fichier")
    lignes.sort(key=lambda ligne: ligne[0])
    debut = (min(ligne[0] for ligne in lignes) - 20) // 25 * 25
    fin = max(date.today().year, max(ligne[1] for ligne in lignes))
    largeur, gauche, droite, haut, rang = 2400, 380, 2340, 530, 22
    x = lambda a: gauche + (a - debut) / (fin - debut) * (droite - gauche)

    def txt(tx, ty, contenu, attributs=""):
        return f'<text x="{tx:.0f}" y="{ty:.0f}" {attributs}>{escape(str(contenu))}</text>'

    hauteur = haut + rang * len(lignes) + 80
    bas = haut + rang * len(lignes)
    svg = [f'<rect width="{largeur}" height="{hauteur}" fill="#fff"/>',
           txt(24, 50, donnees.get("titre", "Notre famille"), 'font-size="32" font-weight="700"')]
    for i, (a, b, libelle) in enumerate(r for r in REGIMES if r[1] > debut and r[0] < fin):
        x1, x2 = x(max(a, debut)), x(min(b, fin))
        svg.append(f'<rect x="{x1:.0f}" y="110" width="{x2 - x1:.0f}" height="40" fill="{("#c4d4e8", "#dce6f2")[i % 2]}"/>')
        if x2 - x1 > len(libelle) * 8:
            svg.append(txt((x1 + x2) / 2, 136, libelle, 'text-anchor="middle" font-size="14"'))
        else:
            svg.append(f'<text transform="translate({(x1 + x2) / 2:.0f} 104) rotate(-35)" font-size="13">{escape(libelle)}</text>')
    for i, (a, libelle) in enumerate(f for f in FAITS if debut <= f[0] <= fin):
        ty = 180 + i % 8 * 40
        ancre = 'text-anchor="end"' if x(a) > droite - 330 else ""
        svg.append(f'<line x1="{x(a):.0f}" x2="{x(a):.0f}" y1="150" y2="{bas}" stroke="#1f3a5f" stroke-dasharray="2 5" opacity=".45"/>')
        svg.append(txt(x(a) + (-6 if ancre else 6), ty, f"{a} · {libelle}",
                       f'{ancre} font-size="13" paint-order="stroke" stroke="#fff" stroke-width="5"'))
    for i, (a, b, ne, mort, p) in enumerate(lignes):
        y = haut + i * rang
        x1, x2 = x(a), max(x(b), x(a) + 5)
        dates = f"{ne} – {mort}" if ne and mort else f"naissance {ne}" if ne else f"décès {mort}" if mort else f"cité {a}"
        a_gauche = x2 > droite - 180 or (ne and not mort)
        svg.append(txt(gauche - 14, y + 13, nom(p), 'text-anchor="end" font-size="13"'))
        svg.append(f'<rect x="{x1:.0f}" y="{y + 3}" width="{x2 - x1:.0f}" height="11" rx="3" fill="#35507a" opacity="{1 if ne and mort else .45}"/>')
        svg.append(txt(x1 - 8 if a_gauche else x2 + 8, y + 13, dates,
                       ('text-anchor="end" ' if a_gauche else "") + 'font-size="12" fill="#52606f"'))
    for a in range(debut, fin + 1, 25):
        svg.append(txt(x(a), bas + 22, a, 'text-anchor="middle" font-size="13" fill="#52606f"'))
    svg.append(txt(24, bas + 56, f"Barre claire : date de naissance ou de décès manquante. Sans aucune date : {sans_date}.",
                   'font-size="13" fill="#52606f"'))
    return (f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>Frise de famille</title>'
            f'<style>@page{{size:{largeur}px {hauteur}px;margin:0}}body{{margin:0}}svg{{display:block}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{largeur}" height="{hauteur}" '
            f'font-family="Arial, sans-serif" fill="#15202e">{"".join(svg)}</svg></html>')


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("arbre")
    args.add_argument("-o", "--sortie", default="frise.html")
    args.add_argument("--inclure-vivants", action="store_true", help="avec l'accord des personnes concernées")
    options = args.parse_args()
    with open(options.arbre, encoding="utf-8") as f:
        donnees = json.load(f)
    with open(options.sortie, "w", encoding="utf-8") as f:
        f.write(frise(donnees, options.inclure_vivants))
    print(f"{options.sortie} écrit : l'ouvrir dans un navigateur, puis « Imprimer » pour un PDF d'une page", file=sys.stderr)


if __name__ == "__main__":
    main()
