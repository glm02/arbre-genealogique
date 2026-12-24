# Skill « arbre-genealogique »

![Aperçu (noms fictifs)](docs/apercu.png)

Skill pour Claude Code : construire un arbre généalogique prouvé, source par source (France, outre-mer compris), avec sortie Figma ou HTML.

## Installation

```bash
git clone <adresse-de-ce-dépôt> ~/.claude/skills/arbre-genealogique
```

## Contenu

- `SKILL.md` : la méthode et les règles de preuve.
- `references/sources.md` : sites, API et données ouvertes.
- `scripts/insee.py` : recherche dans les décès INSEE (matchID).
- `scripts/arbre_html.py` : génère un arbre HTML depuis un JSON (exemple fictif dans `assets/`).

## Règles

Les captchas et les blocages ne sont pas contournés, et les conditions de chaque site sont respectées. Ne publiez pas de données sur des personnes vivantes sans leur accord.
