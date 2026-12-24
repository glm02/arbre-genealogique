#!/usr/bin/env python3
"""Génère un arbre ascendant en une page HTML autonome à partir d'un JSON."""

import argparse
import json
import sys
from html import escape

STATUTS = {"prouve": "prouvé", "a_confirmer": "à confirmer", "hypothese": "hypothèse"}

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f4f5f7;color:#16181d;font:15px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}
header,main,footer{padding:20px 24px}
h1{margin:0 0 4px;font-size:1.6rem}
h2{font-size:1.1rem;margin:24px 0 12px}
header p,footer{color:#444a55;margin:4px 0}
.legende{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.defile{overflow-x:auto;padding-bottom:12px}
.noeud{display:flex;align-items:center;width:max-content}
.carte{width:250px;flex:none;background:#fff;border:1px solid #c9ced8;border-radius:12px;padding:12px 14px;overflow-wrap:anywhere}
.carte.hypothese{border-style:dashed}
.carte h3{margin:0 0 6px;font-size:1rem}
.carte p{margin:2px 0}
.role{font-size:.78rem;color:#4d5461;margin:0 0 2px}
.pastille{display:inline-block;border-radius:99px;padding:1px 10px;font-size:.78rem;font-weight:600;border:1px solid;margin-top:6px}
.pastille.prouve{color:#0d5b2c;background:#e6f5ec}
.pastille.a_confirmer{color:#7a4600;background:#fff3df}
.pastille.hypothese{color:#41366f;background:#efecfb;border-style:dashed}
details{margin-top:8px;font-size:.85rem}
summary{cursor:pointer}
details ul{margin:6px 0 0;padding-left:18px}
a{color:#0b4fb3}
.parents{display:flex;flex-direction:column;margin-left:24px;position:relative}
.parents::before{content:"";position:absolute;left:-24px;top:50%;width:12px;border-top:2px solid #8b93a3}
.branche{position:relative;padding:8px 0 8px 12px}
.branche::before{content:"";position:absolute;left:-12px;top:50%;width:24px;border-top:2px solid #8b93a3}
.branche::after{content:"";position:absolute;left:-12px;top:0;bottom:0;border-left:2px solid #8b93a3}
.branche:first-child::after{top:50%}
.branche:last-child::after{bottom:50%}
.branche:only-child::after{display:none}
.renvoi{width:250px;background:#fff;border:1px dashed #8b93a3;border-radius:12px;padding:10px 14px}
.autres{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-start}
@media (max-width:900px){
header,main,footer{padding:16px}
.defile{overflow:visible}
.noeud{flex-direction:column;align-items:stretch;width:auto}
.carte,.renvoi{width:100%;max-width:520px}
.parents{margin:0 0 0 8px;padding-left:12px}
.parents::before{display:none}
.branche{padding:10px 0 0}
.branche::before{left:-12px;top:38px;width:12px}
.branche::after{left:-12px}
.branche:first-child::after{top:0}
.branche:last-child::after{bottom:auto;height:38px}
.branche:only-child::after{display:block;height:38px}
}
@media print{body{background:#fff}.defile{overflow:visible}}
"""

MEANDRE = (
    "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='40'%3E"
    "%3Cpath d='M0 34H34V6H8V26H26V14H17V19M34 34H40' fill='none' stroke='%23d98243' stroke-width='4.5'/%3E%3C/svg%3E\")"
)

CSS_GREC = """
body{background:#c06428;color:#15100d;font-family:P052,Palatino,"Palatino Linotype",serif}
body::before,body::after{content:"";display:block;height:52px;background:#15100d MEANDRE repeat-x 0 6px}
header{text-align:center}
h1,h2,.carte h3{text-transform:uppercase;letter-spacing:.08em}
h1{font-size:2.2rem}
header p,footer{color:#15100d;text-align:center}
.legende{justify-content:center}
.carte,.renvoi{background:#15100d;color:#f2e3c6;border:1px solid #15100d;border-radius:2px;outline:1px solid #d98243;outline-offset:-6px;padding:16px 18px}
.carte.hypothese{border:2px dashed #15100d;outline-style:dashed}
.role{color:#e59a5c}
a{color:#f0b27c}
.pastille{border-radius:2px;background:#f2e3c6}
.pastille.prouve{color:#1d4a27;background:#f2e3c6}
.pastille.a_confirmer{color:#6b3d00;background:#f2c879}
.pastille.hypothese{color:#7d241b;background:#f2e3c6}
.parents::before,.branche::before,.branche::after{border-color:#15100d;border-width:3px}
@media (max-width:900px){h1{font-size:1.4rem}}
""".replace("MEANDRE", MEANDRE)


def texte(valeur):
    return escape(str(valeur), quote=True)


class Arbre:
    def __init__(self, donnees, inclure_vivants=False, theme="clair"):
        self.theme = theme
        self.donnees = donnees
        self.inclure_vivants = inclure_vivants
        self.avertissements = []
        self.personnes = {}
        for personne in donnees.get("personnes", []):
            cle = str(personne.get("id", ""))
            if not cle or cle in self.personnes:
                raise ValueError(f"identifiant absent ou en double : {cle!r}")
            self.personnes[cle] = personne
        self.ancres = {cle: f"p{i}" for i, cle in enumerate(self.personnes)}
        self.vues = set()

    def masquee(self, personne):
        return bool(personne.get("vivant")) and not self.inclure_vivants

    def nom(self, cle):
        personne = self.personnes[cle]
        if self.masquee(personne):
            return "Personne vivante"
        complet = f"{personne.get('prenoms', '')} {personne.get('nom', '')}".strip()
        return complet or "Inconnu(e)"

    def statut(self, personne, cle_champ="statut"):
        statut = personne.get(cle_champ) or "hypothese"
        if statut not in STATUTS:
            self.avertissements.append(f"{personne['id']} : statut inconnu {statut!r}, traité en hypothèse")
            return "hypothese"
        if statut == "prouve" and not personne.get("sources"):
            self.avertissements.append(f"{personne['id']} : « prouve » sans source, rétrogradé en « a_confirmer »")
            return "a_confirmer"
        return statut

    def parents(self, personne):
        trouves = []
        for champ, role in (("pere", "Père"), ("mere", "Mère")):
            cle = str(personne.get(champ) or "")
            if cle and cle not in self.personnes:
                self.avertissements.append(f"{personne['id']} : {champ} {cle!r} introuvable")
            elif cle:
                trouves.append((cle, role))
        return trouves

    def evenement(self, libelle, donnee):
        if not donnee:
            return f"<p>{libelle} : <em>inconnu</em></p>"
        morceaux = [texte(donnee[c]) for c in ("date", "lieu") if donnee.get(c)]
        return f"<p>{libelle} : {', '.join(morceaux) or '<em>inconnu</em>'}</p>"

    def sources(self, personne):
        lignes = []
        for source in personne.get("sources") or []:
            libelle = texte(source.get("libelle", "Source sans titre"))
            url = str(source.get("url") or "")
            if url.lower().startswith(("https://", "http://")):
                libelle = f'<a href="{texte(url)}" rel="noopener noreferrer">{libelle}</a>'
            detail = f" : {texte(source['detail'])}" if source.get("detail") else ""
            lignes.append(f"<li>{libelle}{detail}</li>")
        if not lignes:
            return "<p><em>Aucune source</em></p>"
        return f"<details><summary>Sources ({len(lignes)})</summary><ul>{''.join(lignes)}</ul></details>"

    def carte(self, cle, role="", statut_lien=None):
        personne = self.personnes[cle]
        statut = self.statut(personne)
        entete = f'<p class="role">{texte(role)}' if role else ""
        if role:
            entete += f" · lien {STATUTS[statut_lien]}" if statut_lien else ""
            entete += "</p>"
        if self.masquee(personne):
            return (
                f'<article class="carte" id="{self.ancres[cle]}">{entete}<h3>Personne vivante</h3>'
                "<p>Informations masquées</p></article>"
            )
        corps = [f"<h3>{texte(self.nom(cle))}</h3>"]
        if personne.get("variantes"):
            corps.append(f"<p>Aussi écrit : {texte(', '.join(map(str, personne['variantes'])))}</p>")
        corps.append(self.evenement("Naissance", personne.get("naissance")))
        for union in personne.get("mariages") or []:
            avec = str(union.get("avec") or "")
            if avec in self.personnes and self.masquee(self.personnes[avec]):
                continue
            libelle = "Mariage"
            if avec in self.personnes:
                libelle += f" avec {texte(self.nom(avec))}"
            corps.append(self.evenement(libelle, union))
        if not personne.get("vivant"):
            corps.append(self.evenement("Décès", personne.get("deces")))
        if personne.get("note"):
            corps.append(f"<p><em>{texte(personne['note'])}</em></p>")
        corps.append(f'<span class="pastille {statut}">{STATUTS[statut]}</span>')
        corps.append(self.sources(personne))
        return f'<article class="carte {statut}" id="{self.ancres[cle]}">{entete}{"".join(corps)}</article>'

    def noeud(self, cle, role="", statut_lien=None, chemin=()):
        if cle in chemin:
            raise ValueError(f"boucle de filiation autour de {cle!r}")
        if cle in self.vues:
            return f'<div class="renvoi">{texte(role)} : <a href="#{self.ancres[cle]}">{texte(self.nom(cle))}</a> (déjà affiché)</div>'
        self.vues.add(cle)
        personne = self.personnes[cle]
        html = self.carte(cle, role, statut_lien)
        branches = []
        for parent, role_parent in self.parents(personne):
            champ = "statut_pere" if role_parent == "Père" else "statut_mere"
            lien = self.statut(personne, champ)
            branches.append(f'<div class="branche">{self.noeud(parent, role_parent, lien, chemin + (cle,))}</div>')
        if branches:
            html += f'<div class="parents">{"".join(branches)}</div>'
        return f'<div class="noeud">{html}</div>'

    def racines(self):
        voulues = [str(c) for c in self.donnees.get("racines", [])]
        if voulues:
            inconnues = [c for c in voulues if c not in self.personnes]
            if inconnues:
                raise ValueError(f"racines introuvables : {inconnues}")
            return voulues
        parents = {str(p.get(c)) for p in self.personnes.values() for c in ("pere", "mere") if p.get(c)}
        avec_parents = [
            c for c, p in self.personnes.items() if c not in parents and (p.get("pere") or p.get("mere"))
        ]
        return avec_parents or list(self.personnes)[:1]

    def page(self):
        titre = texte(self.donnees.get("titre", "Arbre généalogique"))
        sections = []
        for racine in self.racines():
            if racine not in self.vues:
                titre_section = "Ascendance"
                if not self.masquee(self.personnes[racine]):
                    titre_section += f" de {texte(self.nom(racine))}"
                sections.append(f'<h2>{titre_section}</h2><div class="defile">{self.noeud(racine)}</div>')
        autres = [c for c in self.personnes if c not in self.vues]
        if autres:
            sections.append(f'<h2>Autres personnes</h2><div class="autres">{"".join(self.carte(c) for c in autres)}</div>')
        note = f"<p>{texte(self.donnees['note'])}</p>" if self.donnees.get("note") else ""
        legende = "".join(f'<span class="pastille {c}">{l}</span>' for c, l in STATUTS.items())
        return (
            '<!DOCTYPE html>\n<html lang="fr"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="robots" content="noindex">'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; img-src data:">'
            f"<title>{titre}</title><style>{CSS}{CSS_GREC if self.theme == "grec" else ""}</style></head><body>"
            f'<header><h1>{titre}</h1>{note}<div class="legende">{legende}</div></header>'
            f"<main>{''.join(sections) or '<p>Aucune personne.</p>'}</main>"
            "<footer>Un fait sans acte vu n'est pas prouvé.</footer></body></html>\n"
        )


def main():
    analyse = argparse.ArgumentParser(description=__doc__)
    analyse.add_argument("donnees", help="fichier JSON")
    analyse.add_argument("-o", "--sortie", default="arbre.html")
    analyse.add_argument("--inclure-vivants", action="store_true", help="seulement avec leur accord")
    analyse.add_argument("--theme", choices=("clair", "grec"), default="clair")
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            arbre = Arbre(json.load(fichier), args.inclure_vivants, args.theme)
        page = arbre.page()
    except (OSError, ValueError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    with open(args.sortie, "w", encoding="utf-8") as fichier:
        fichier.write(page)
    for avertissement in dict.fromkeys(arbre.avertissements):
        print(f"Attention : {avertissement}", file=sys.stderr)
    print(f"{args.sortie} : {len(arbre.personnes)} personne(s)")


if __name__ == "__main__":
    main()
