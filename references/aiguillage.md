# Aiguillage : quelle question, quelle source

Adresses et accès : `sources.md` (sources nationales et étrangères) et `departements.md` (un site par département).

## Marche à suivre

1. Dater et localiser la question : quelle commune, quelle année, qui dépendait de qui à cette date.
2. Lire la ligne du tableau ci-dessous.
3. Vérifier que le document est communicable (dernière partie).
4. Vérifier l'accès avant d'aller sur le site : 🤖 ou 📄, l'agent peut essayer ; ⛔, 🚫 ou 🖥️, c'est à l'humain.

## Selon ce qu'on cherche

| Je cherche… | Commencer ici | Puis |
| --- | --- | --- |
| un décès depuis 1970 | matchID (`scripts/insee.py`) | acte à la mairie du décès |
| un décès avant 1970 | tables décennales du département | mentions en marge de la naissance, tables de successions, Mémoire des hommes si guerre |
| une naissance de moins de 75 ans | mairie (descendant ou ayant droit) | livret de famille |
| une naissance, un mariage, un décès de 1793 à 75 ans en arrière | tables décennales puis registre (département) | greffe et commune voisine si lacune |
| un baptême, mariage, sépulture avant 1793 | registres paroissiaux (département) | contrats de mariage chez les notaires |
| la date d'un mariage inconnue | tables décennales des mariages | publications, contrat de mariage |
| qui vivait dans le foyer | listes nominatives de recensement (tous les 5 ans de 1836 à 1936, hors années de guerre) | listes électorales |
| un homme né entre 1847 et 1921 environ | registre matricule, classe = année des 20 ans (département du domicile) | Grand Mémorial, Mémoire des hommes |
| un soldat mort à la guerre | Mémoire des hommes | MémorialGenWeb, monument de la commune |
| un prisonnier de 1914-1918 | Croix-Rouge (CICR) | matricule |
| une Légion d'honneur | Léonore | Ordre de la Libération pour les Compagnons |
| un héritage, des biens | tables des successions et absences, puis déclarations de mutation par décès (série 3 Q) | notaires (série E), hypothèques (série 4 Q) |
| l'histoire d'une maison ou d'une parcelle | cadastre napoléonien (département) | matrices cadastrales, hypothèques |
| un contrat de mariage, un partage | répertoires des notaires (département ; Minutier central pour Paris) | tables de l'enregistrement pour trouver le notaire et la date |
| une naturalisation | décret au Journal officiel, inventaires des Archives nationales | dossier aux Archives nationales ; dossiers d'étrangers au département |
| un Alsacien-Mosellan parti en 1871-1873 | listes d'optants (Bulletin des lois, Archives d'Alsace, AN BB/31) | recensements du département d'arrivée |
| un bagnard | ANOM, base des condamnés | dossier en salle à Aix, procès aux archives du département de condamnation |
| un condamné, un détenu | registres d'écrou, jugements (séries Y et U) | presse |
| un fait divers, un portrait, une profession | presse (Gallica, RetroNews), annuaires | délibérations communales |
| un Parisien avant 1860 | état civil reconstitué (Archives de Paris) | Minutier central |
| une origine outre-mer | ANOM | archives territoriales |
| une origine étrangère | acte français qui nomme le lieu exact (mariage, décès, naturalisation, matricule) | puis le pays |

Sans commune : matchID (depuis 1970), matricules et tables de successions indexés, relevés d'associations. Sans lieu précis, ne pas chercher un homonyme au hasard.

## Cas particuliers selon le territoire

| Territoire et période | Où | Attention |
| --- | --- | --- |
| Savoie et Haute-Savoie avant 1860 | registres tenus par les curés (royaume de Sardaigne, hors parenthèse française 1792-1815) ; archives des deux départements | pas de tables décennales françaises ; actes en latin ou en français ; tabellion et insinuation pour les contrats, mappe sarde pour les parcelles ; archives d'État à Turin |
| Comté de Nice avant 1860 | registres paroissiaux (archives diocésaines pour les plus anciens, à vérifier) ; Archives des Alpes-Maritimes | actes en italien ou en latin ; état civil français seulement 1792-1814 puis à partir de 1860 |
| Alsace-Moselle 1871-1918 | état civil aux archives (Alsace, Moselle) | actes en allemand ; pas de registre matricule français pour les conscrits de l'armée allemande ; livre foncier à la place des hypothèques |
| Paris avant 1860 | état civil reconstitué | registres détruits en 1871 : une partie seulement des actes existe |
| Anciennes colonies, Algérie comprise | ANOM | les actes récents se demandent au Service central d'état civil (Nantes) |
| Frontière suisse | archives cantonales, communes d'origine | état civil fédéral depuis 1876 ; avant, registres paroissiaux ou cantonaux |
| Frontière belge | Archives de l'État (AGATHA) | tables décennales aussi ; communes fusionnées en 1977 |

## Communicabilité (archives publiques)

Source : [tableau des Archives de France, reproduit par les Archives d'Alsace](https://archives.alsace.eu/media/0pomlfwp/delais-code-du-patrimoine.pdf) (articles L.213-1 et L.213-2 du code du patrimoine, édition de mars 2017). Légifrance refuse les automates : faire vérifier le texte en vigueur par l'humain.

| Document | Délai |
| --- | --- |
| registre des décès | immédiat |
| registres de naissance et de mariage | 75 ans |
| minutes et répertoires des notaires | 75 ans (100 ans si une personne mineure est concernée, ou 25 ans après le décès) |
| enquêtes de police, affaires jugées | 75 ans (100 ans si mineur, ou 25 ans après le décès) |
| enquêtes statistiques sur la vie privée (recensements) | 75 ans |
| documents touchant à la vie privée (cas général) | 50 ans |
| secret médical | 25 ans après le décès, ou 120 ans après la naissance |

Le délai court à partir du document le plus récent du registre ou du dossier. La copie intégrale d'un acte récent reste ouverte à l'intéressé, au conjoint, aux ascendants et descendants ([service-public.gouv.fr](https://www.service-public.gouv.fr/particuliers/vosdroits/F1427)). Une dérogation peut être demandée aux archives.

## Leçons de terrain

- **Beaucoup de sites refusent les automates**, et cela change d'un jour à l'autre (captcha, 403, preuve de travail, redirection JavaScript, `robots.txt` qui nomme l'agent, service fermé des semaines pour sécurité). Ne pas contourner ; passer la main.
- **Demander à l'humain une capture de la page entière**, avec la commune, le type de registre, les années, la **cote** et le **numéro de vue** (« vue 45/210 »), puis un gros plan de l'acte. Sans cote ni vue, on ne retrouve pas la pièce.
- **Donner à l'humain un chemin précis** : adresse du site, rubrique, commune, type d'acte, années à feuilleter.
- **Le nom change d'un acte à l'autre** (lettres doublées, finales muettes, particule collée, accent, forme latine ou dialectale). Chercher à la sonorité, noter chaque graphie telle qu'écrite.
- **Un index, un relevé ou un arbre en ligne ne prouve rien** : il sert à trouver l'acte, qu'il faut lire.
- **Recalculer âges et dates** : âge déclaré contre date de naissance, ordre naissance-mariage-décès, parent ni trop jeune ni trop vieux. Le 29 février n'existe que les années bissextiles (1800 et 1900 ne le sont pas, 2000 l'est).
- **Calendrier républicain** : noter la date d'origine et la convertir.
- **Une commune a pu changer de nom, de département ou fusionner** : vérifier avant de conclure à l'absence.
- **Recherche vide** : écrire ce qui a été fouillé (site, registre, années, graphies).
