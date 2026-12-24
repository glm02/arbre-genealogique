# Sources généalogiques

Contrôle effectué le **24/12/2026**. Les sites changent : revérifier avant de s'y fier.

| Marque | Sens |
| --- | --- |
| ✅ | l'adresse a répondu à une requête automatique |
| ⛔ | le site refuse l'automate (403 ou protection) : il se consulte **à la main dans un navigateur**, sans contournement |
| ❔ | pas de réponse ou adresse non confirmée lors du contrôle |
| n.v. | information non vérifiée : à contrôler sur le site |

La marque porte sur l'adresse, pas sur le contenu. « Gratuit », « compte » et les années ne sont fiables que là où ils ne sont pas suivis de « n.v. ».

## France

### Décès depuis 1970

| Source | Couvre | Accès | API |
| --- | --- | --- | --- |
| ✅ [matchID](https://deces.matchid.io/) | décès du fichier INSEE ; service indépendant de l'INSEE | gratuit, recherche sans compte | oui, [documentation](https://deces.matchid.io/deces/api/v1/docs) |
| ✅ [data.gouv.fr, fichier des personnes décédées](https://www.data.gouv.fr/datasets/fichier-des-personnes-decedees) | fichiers INSEE depuis 1970, annuels, trimestriels et mensuels | gratuit, Licence Ouverte 2.0 | fichiers texte à télécharger |
| ✅ [Présentation INSEE](https://www.insee.fr/fr/information/4190491) | description du fichier | gratuit | non |

```bash
curl -A agent-local 'https://deces.matchid.io/deces/api/v1/search?lastName=Curie&firstName=Marie&size=3'
curl -A agent-local 'https://www.data.gouv.fr/api/1/datasets/fichier-des-personnes-decedees/'
```

Paramètres utiles de matchID : `birthDate`, `birthCity`, `birthDepartment`, `deathDate`, `deathCity`, `fuzzy`, `size`, `page`. Dates en `JJ/MM/AAAA` à l'envoi, en `AAAAMMJJ` dans la réponse. Limites de débit non documentées : rester modéré.

### Actes, archives, militaire, distinctions

| Source | Couvre | Accès | API |
| --- | --- | --- | --- |
| ✅ [FranceArchives, annuaire des départements](https://francearchives.gouv.fr/fr/annuaire/departements) | point de départ vers chaque service d'archives et son site | gratuit | non utilisée ici |
| ✅ [FranceArchives, recherche](https://francearchives.gouv.fr/fr/search) | inventaires de nombreux services | gratuit | n.v. |
| ✅ [Archives de Paris](https://archives.paris.fr/) | état civil, tables décennales, recensements 1926 à 1946 ; années limites n.v. | gratuit n.v. | n.v. |
| ✅ [Service historique de la Défense](https://www.servicehistorique.sga.defense.gouv.fr/) | dossiers militaires | n.v. | non |
| ❔ [Mémoire des hommes](https://www.memoiredeshommes.sga.defense.gouv.fr/) (✅ aussi [cette adresse](https://www.memoiredeshommes.defense.gouv.fr/)) | morts pour la France (1914-1918 notamment), journaux des unités | gratuit (source secondaire) | n.v. |
| ✅ [MémorialGenWeb](https://www.memorialgenweb.org/) | monuments aux morts, soldats, résistants, victimes civiles, sépultures, déportés ; bénévole, CC BY-NC-SA | gratuit n.v. | n.v. |
| ✅ [Léonore](https://www.leonore.archives-nationales.culture.gouv.fr/) | titulaires de la Légion d'honneur morts avant 1977 (environ 390 000 dossiers, lacunes possibles) | gratuit n.v. | n.v. |
| ✅ [Archives nationales, salle virtuelle](https://www.siv.archives-nationales.culture.gouv.fr/siv/cms/content/helpGuide.action) | inventaires, naturalisations, notaires de Paris n.v. | n.v. | n.v. |
| ✅ [Notaires de France](https://www.notaires.fr/) | annuaire des études ; les minutes anciennes sont aux archives départementales | n.v. | non |
| ✅ [POP, culture](https://pop.culture.gouv.fr/) | bases du patrimoine | gratuit n.v. | n.v. |

Grand Mémorial (index des matricules de 1914-1918) : son ancienne adresse sur culture.fr renvoie désormais vers un portail de données. Disponibilité ❔.

Registres matricules et recensements : passer par le site des archives du département.

### Demander un acte (service-public.gouv.fr)

| Acte | Page | Qui peut demander la copie intégrale |
| --- | --- | --- |
| ✅ Naissance | [F1427](https://www.service-public.gouv.fr/particuliers/vosdroits/F1427) | intéressé, conjoint ou partenaire de PACS, ascendants, descendants, professionnels habilités ; tout public après 75 ans (ou 25 ans après le décès si plus court) |
| ✅ Mariage | [F1432](https://www.service-public.gouv.fr/particuliers/vosdroits/F1432) | mêmes règles ; l'extrait sans filiation est ouvert à tous |
| ✅ Décès | [F1444](https://www.service-public.gouv.fr/particuliers/vosdroits/F1444) | toute personne ; décès à l'étranger : Service central d'état civil (Nantes) |

La démarche est gratuite : se méfier des sites intermédiaires payants. Voir aussi ✅ [la fiche CNIL sur les fichiers d'état civil](https://www.cnil.fr/fr/les-fichiers-detat-civil).

### Outre-mer

| Source | Couvre | Remarques |
| --- | --- | --- |
| ⛔ [ANOM, recherche](https://recherche-anom.culture.gouv.fr/) | Archives nationales d'outre-mer : état civil des anciennes colonies et outre-mer, registres matricules (Réunion, Guyane notamment) ; années variables selon le territoire, n.v. | protection anti-robot : à la main dans un navigateur ; gratuit n.v. |
| ❔ [Archives territoriales de Guyane](https://archives.ctguyane.fr/) | inventaires partiels ; état civil ancien surtout via l'ANOM | adresse trouvée par recherche web, sans réponse au contrôle |
| ✅ [Archives de Guadeloupe](https://www.archivesguadeloupe.fr/) | archives départementales | contenu en ligne n.v. |
| ⛔ [Patrimoines Martinique](https://www.patrimoines-martinique.org/) | archives territoriales | contenu en ligne n.v. |
| ✅ [Archives départementales de La Réunion](https://www.departement974.fr/archives-departementales) | portail du Département | contenu en ligne n.v. ; des interruptions ont été annoncées en 2026 |
| ❔ Mayotte | registres anciens signalés à l'ANOM | pas de portail d'archives confirmé |
| ✅ [GHC, généalogie de la Caraïbe](https://www.ghcaraibe.org/) | association Antilles | n.v. |
| ✅ [AnchouKaj](https://www.anchoukaj.org/) | base autour de l'esclavage et des affranchis des Antilles n.v. | n.v. |
| ✅ [Manioc](https://www.manioc.org/) | bibliothèque numérique Caraïbe, Amazonie, Guyane | gratuit n.v. |

Autres collectivités (Polynésie, Nouvelle-Calédonie, Saint-Pierre-et-Miquelon…) : commencer par l'ANOM, puis le service d'archives local (n.v.).

### Bibliothèques, presse, lieux

| Source | Couvre | Accès | API |
| --- | --- | --- | --- |
| ⛔ [Gallica](https://gallica.bnf.fr/) | livres, presse, annuaires numérisés | gratuit n.v. | SRU et IIIF, [documentation recherche](https://api.bnf.fr/index.php/fr/api-gallica-de-recherche) ✅, [documentation IIIF](https://api.bnf.fr/fr/api-iiif-de-recuperation-des-images-de-gallica) ✅ |
| ✅ [api.bnf.fr](https://api.bnf.fr/) | catalogue des API de la BnF | gratuit n.v. | oui |
| ✅ [data.bnf.fr](https://data.bnf.fr/) | notices d'auteurs, de personnes, d'œuvres | gratuit | [SPARQL](https://data.bnf.fr/sparql) ✅ |
| ✅ [RetroNews](https://www.retronews.fr/) | plus de 2000 titres de presse, 1631 à 1954 | offres par abonnement ; part gratuite n.v. | n.v. |
| ✅ [geo.api.gouv.fr](https://geo.api.gouv.fr/communes?nom=Chalon&fields=nom,code,codeDepartement&limit=2) | communes actuelles (code INSEE, département) | gratuit, sans compte | oui |
| ✅ [Annuaire de l'administration](https://lannuaire.service-public.gouv.fr/) | coordonnées des mairies et archives | gratuit, sans compte | oui |
| ✅ [Géocodage Géoplateforme](https://data.geopf.fr/geocodage/search?q=Mairie+Chalon&limit=1) | adresses | gratuit, sans compte | oui |
| ✅ [cartes.gouv.fr](https://cartes.gouv.fr/explorer-les-cartes/) | cartes, dont anciennes n.v. | gratuit n.v. | n.v. |

```bash
curl -A agent-local 'https://data.bnf.fr/sparql?query=SELECT%20*%20WHERE%20%7B%3Fs%20%3Fp%20%3Fo%7D%20LIMIT%201&format=application%2Fsparql-results%2Bjson'
curl -A agent-local 'https://geo.api.gouv.fr/communes?nom=Chalon&fields=nom,code,codeDepartement&limit=2'
curl -A agent-local 'https://api-lannuaire.service-public.gouv.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?limit=1&where=code_insee_commune%3D%2271076%22%20and%20pivot%20like%20%22mairie%22&select=nom,adresse_courriel,site_internet'
```

Exemple de recherche Gallica, documenté mais **non testé** (403 à l'automate) :
`https://gallica.bnf.fr/SRU?version=1.2&operation=searchRetrieve&query=gallica%20all%20%22genealogie%22&maximumRecords=1`

L'ancienne API Adresse (`api-adresse.data.gouv.fr`) répondait encore au contrôle ; préférer la Géoplateforme.

### Portails généalogiques et entraide

| Source | Couvre | Accès | Remarques |
| --- | --- | --- | --- |
| ⛔ [Geneanet](https://www.geneanet.org/) | arbres, relevés, registres | gratuit avec compte, options payantes n.v. | ses conditions interdisent les outils d'accès automatique : **à la main uniquement** |
| ✅ [Filae](https://www.filae.com/) | actes indexés, archives françaises n.v. | payant n.v. | `genealogie.com` y redirige ; pas d'API connue |
| ✅ [Généabank](https://www.geneabank.org/) | relevés d'associations | adhésion à une association n.v. | |
| ⛔ [Geneawiki](https://fr.geneawiki.com/) | encyclopédie, fiches par commune et par archive | gratuit n.v. | |
| ✅ [Revue française de généalogie](https://www.rfgenealogie.com/) | actualité des mises en ligne | partiellement gratuit n.v. | |
| ✅ [MyHeritage](https://www.myheritage.fr/) | arbres, bases internationales | payant n.v. | |
| ⛔ [Ancestry](https://www.ancestry.fr/) | arbres, bases internationales | payant n.v. | |

## International

| Source | Couvre | Accès | API |
| --- | --- | --- | --- |
| ⛔ [FamilySearch](https://www.familysearch.org/) | registres numérisés du monde entier | gratuit avec compte n.v. | [programme développeurs](https://www.familysearch.org/developers/) sur inscription n.v. |
| ✅ [Arolsen Archives](https://collections.arolsen-archives.org/) | plus de 40 millions de documents sur les victimes des persécutions nazies | ouvert à tous | n.v. |
| ⛔ [Antenati](https://antenati.cultura.gov.it/) | Italie, état civil | gratuit n.v. | pas de miroir ni d'aspiration |
| ✅ [Archives de l'État en Belgique](https://agatha.arch.be/en/) | Belgique, personnes et registres | gratuit, compte n.v. | n.v. |
| ✅ [Matricula](https://data.matricula-online.eu/) | registres paroissiaux (Autriche, Allemagne et voisins n.v.) | gratuit n.v. | n.v. |
| ✅ [Geneteka](https://geneteka.genealodzy.pl/) | Pologne, avec des données d'Ukraine, Biélorussie et Lituanie | recherche en ligne | n.v. |
| ✅ [FreeBMD](https://www.freebmd.org.uk/) | Angleterre et pays de Galles, index des actes | gratuit n.v. | n.v. |
| ✅ [The National Archives](https://www.nationalarchives.gov.uk/) | Royaume-Uni | partiellement payant n.v. | oui, n.v. |
| ✅ [ScotlandsPeople](https://www.scotlandspeople.gov.uk/) | Écosse | payant à l'acte n.v. | n.v. |
| ⛔ [IrishGenealogy](https://www.irishgenealogy.ie/) | Irlande | gratuit n.v. | n.v. |
| ✅ [Ellis Island](https://www.statueofliberty.org/arrival-search/) | arrivées à New York | compte n.v. | n.v. |
| ✅ [JewishGen](https://www.jewishgen.org/) | généalogie juive | compte n.v. | n.v. |
| ⛔ [Yad Vashem](https://www.yadvashem.org/) | victimes de la Shoah | gratuit n.v. | n.v. |
| ✅ [WikiTree](https://www.wikitree.com/) | arbre collaboratif (indices, pas preuves) | gratuit n.v. | [API](https://github.com/wikitree/wikitree-api) ✅, débit limité ; réponse 202 à l'automate sur le site |
| ✅ [Wikidata](https://query.wikidata.org/) | personnes notables seulement | gratuit, sans compte | SPARQL |
| ⛔ [Find a Grave](https://www.findagrave.com/) | tombes | gratuit n.v. | n.v. |

```bash
curl -A agent-local -H 'Accept: application/sparql-results+json' 'https://query.wikidata.org/sparql?query=SELECT%20%3Fb%20WHERE%7Bwd%3AQ535%20wdt%3AP569%20%3Fb%7D'
curl -A agent-local 'https://api.wikitree.com/api.php?action=getProfile&key=Clemens-1&fields=Name,BirthDate'
```

La requête WikiTree a répondu « Limit exceeded » au contrôle : son format de réponse est n.v.

Non joints au contrôle (❔), à retrouver par un moteur de recherche : PARES (Espagne), Grands livres de la Croix-Rouge (prisonniers de 1914-1918), Commonwealth War Graves Commission.
