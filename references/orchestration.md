# Orchestrer des IA sur une recherche généalogique

Chercher et vérifier sont deux métiers différents. Une IA qui fait les deux valide ses propres erreurs.

## Les rôles

| Rôle | Fait | Ne fait pas |
| --- | --- | --- |
| **Chef d'orchestre** (l'assistant principal) | tient l'arbre, choisit les trous à combler, rédige les consignes, lit lui-même chaque image, attribue le statut | recopier un rapport dans l'arbre sans avoir vu la pièce |
| **Chercheur** (sous-agent) | une branche ou une question, sources ouvertes, rapport avec liens et cotes | conclure, écrire dans l'arbre |
| **Assistant de navigation** (dans le navigateur de l'utilisateur) | ouvrir les registres en ligne, feuilleter, capturer les pages | contourner un captcha ou des conditions d'utilisation, créer un compte, envoyer quoi que ce soit |
| **Humain** | captchas, courriers, papiers de famille, arbitrages | |

Sans sous-agents, garder les mêmes étapes l'une après l'autre : chercher, puis relire à froid.

## La boucle

1. **Lister les trous** : `python3 scripts/trous.py arbre.json`.
2. **Trier** : d'abord ce qui débloque le plus (un lien non prouvé près de la racine porte toute la branche au-dessus).
3. **Déléguer** une question précise par agent. Pas deux agents sur la même branche.
4. **Recevoir** un rapport et des pièces.
5. **Vérifier** chaque pièce en la lisant.
6. **Reporter** dans l'arbre avec statut et source.
7. **Journaliser** les échecs, pour ne pas les refaire. Recommencer.

## La consigne à donner

Une bonne consigne contient tout : l'agent ne connaît rien de la conversation.

```text
QUESTION : qui sont les parents d'Anatole VIRELOUP (fictif), né en 1899 à
Valbrume-les-Étangs ?
CE QU'ON SAIT : marié en 1928 à Roquenuage (acte n° 3, lu). Variantes : Virloup, Vire-Loup.
OÙ CHERCHER : tables décennales 1893-1902, puis le registre des naissances ;
à défaut le matricule, classe 1919 ; puis le recensement de 1901.
DÉJÀ ESSAYÉ : ...
INTERDIT : contourner un captcha ou un blocage, créer un compte, envoyer un
courrier, chercher des personnes vivantes, mettre une identité réelle dans une requête.
ARRÊT : au premier acte qui nomme les parents, ou après les trois sources ci-dessus.
RAPPORT : pour chaque fait, la citation exacte, la cote, le numéro d'acte, la vue,
le lien, la capture de la page ENTIÈRE. Écrire « pas trouvé » avec ce qui a été
fouillé. Séparer « lu sur l'image » de « déduit ».
```

## Contrôler le rapport

Un rapport est une piste, même quand il dit « prouvé ».

- **Pièce annoncée mais absente** : le fait reste « à confirmer ». Compter les fichiers reçus.
- **Doublons** : comparer les empreintes (`md5sum`) avant de relire.
- **Capture coupée** : une marge ou une moitié de page ne prouve que ce qu'on y voit.
- **Lecture** : relire soi-même dates, mois, chiffres et noms. Les confusions les plus courantes : mars et avril, 1 et 7, u et n, numéro d'acte et numéro de page.
- **Conclusion trop large** : « la lignée est prouvée » peut vouloir dire que A, B et C le sont, mais pas le lien entre C et votre grand-parent. Vérifier chaque maillon séparément.
- **Homonymes** : même nom, même ville, bonne époque ne font pas une filiation. Exiger la phrase de l'acte qui relie la personne à son enfant, puis vérifier les âges (`scripts/trous.py`).
- **Objectif chiffré** (« 200 noms ») : à ne pas donner à un agent ; il recopie des arbres et prend des homonymes.
- **Contradiction** avec un acte déjà lu : le dire à l'agent, avec la référence, et lui faire revérifier.

## Lire une image ou un PDF

Agrandir avant de lire, zone par zone :

```bash
pdftoppm -r 300 -png -f 1 -l 1 -singlefile capture.pdf page
convert page.png -crop 1200x400+200+900 +repage zoom.png
```

Si le zoom reste flou, la capture est trop petite : demander une image plus nette, écrire `[illisible]`, ne pas deviner.

## La mémoire de famille

« Ma grand-mère confirme » mérite d'être noté avec qui l'a dit et quand, au statut « hypothèse » (tradition familiale) : c'est une piste forte, pas un acte. Poser des questions fermées et vérifiables (« Untel avait-il un frère prénommé ainsi ? ») plutôt que « tu te souviens de quelque chose ? ».

## Quand s'arrêter

- Le registre n'est pas en ligne ou l'acte n'est pas encore communicable : le noter, proposer la demande à la mairie, ne pas insister.
- Trois recherches vides sur la même question : changer d'angle (frères et sœurs, témoins, matricule, recensement) au lieu de relancer la même.
