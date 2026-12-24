# Sources généalogiques gratuites

Contrôle effectué le **24/12/2026**, avec l'identifiant `agent-local`. Les sites changent : revérifier avant de s'y fier. Quelle source pour quelle question : `aiguillage.md`. Sites des départements : `departements.md`.

| Accès | Sens pour un agent |
| --- | --- |
| 🤖 | API ou téléchargement prévu pour les programmes |
| 📄 | page qui a répondu à une requête ; la recherche elle-même n'a pas été essayée, sauf mention |
| 🖥️ | application ou visionneuse en JavaScript : à l'humain, ou à un assistant de navigation si les conditions du site le permettent |
| ⛔ | captcha, 403 ou anti-robot : **à l'humain**, sans contournement |
| 🚫 | `robots.txt` refuse l'agent : **à l'humain** |
| ❔ | pas de réponse ou adresse non confirmée |
| n.v. | information non vérifiée |

La marque porte sur l'accès, pas sur le contenu. Les périodes et la gratuité viennent de la connaissance générale des fonds : les confirmer sur le site quand un résultat en dépend. Lire le `robots.txt` avant toute série de requêtes.

## 1. Décès depuis 1970

| Source | Contenu, période, zone | Coût | Accès |
| --- | --- | --- | --- |
| [matchID](https://deces.matchid.io/) | fichier INSEE des décès (service indépendant de l'INSEE), France et décès à l'étranger déclarés | gratuit, sans compte | 🤖 [documentation de l'API](https://deces.matchid.io/deces/api/v1/docs) |
| [data.gouv.fr, personnes décédées](https://www.data.gouv.fr/datasets/fichier-des-personnes-decedees) | fichiers INSEE annuels, trimestriels, mensuels depuis 1970 | gratuit, Licence Ouverte | 🤖 fichiers texte |
| [INSEE, présentation du fichier](https://www.insee.fr/fr/information/4190491) | description et limites | gratuit | 📄 |

```bash
curl -A agent-local 'https://deces.matchid.io/deces/api/v1/search?lastName=Curie&firstName=Marie&size=3'
curl -A agent-local 'https://www.data.gouv.fr/api/1/datasets/fichier-des-personnes-decedees/'
```

Paramètres : `birthDate`, `birthCity`, `birthDepartment`, `deathDate`, `deathCity`, `fuzzy`, `size`, `page`. Dates en `JJ/MM/AAAA` à l'envoi, `AAAAMMJJ` en réponse. Lacunes et erreurs de saisie possibles ; rester modéré.

## 2. État civil, paroissiaux, tables, recensements, fonds départementaux

En général gratuit et sans compte, sur le site des archives du département (`departements.md`) :

| Fonds | Contenu | Période usuelle |
| --- | --- | --- |
| registres paroissiaux | baptêmes, mariages, sépultures | XVIe siècle à 1792 |
| état civil | naissances, mariages, décès, mentions marginales | depuis 1793, en ligne jusqu'à environ un siècle |
| tables décennales | index par commune et par décennie | depuis 1793 |
| listes nominatives de recensement | foyer, âges, métiers, parfois lieu de naissance | 1836 à 1936, puis après 1945 selon les sites |
| registres matricules | parents, adresses, signalement, services | classes 1867 à 1921 en général |
| tables de successions et absences (3 Q) | date de décès, héritiers, renvoi aux déclarations | fin XVIIIe à milieu XXe siècle |
| hypothèques (4 Q) | ventes, inscriptions | 1798 à 1955 |
| notaires (3 E) | contrats, partages, testaments | jusqu'à 75 ans en arrière |
| cadastre | plans et matrices | XIXe et XXe siècles |
| écrou, justice (Y, U) | détenus, jugements | selon les délais |

Autres entrées :

| Source | Contenu | Accès |
| --- | --- | --- |
| [Annuaire de l'administration, API](https://api-lannuaire.service-public.gouv.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?limit=1) | mairies, archives : adresses, courriels, sites | 🤖 |
| [FranceArchives](https://francearchives.gouv.fr/fr/search) | inventaires et annuaire des services d'archives | ⛔ redirection JavaScript |
| [Archives de Paris](https://archives.paris.fr/archives-numerisees) | état civil reconstitué avant 1860, état civil depuis 1860, recensements, matricules | 📄 pages, 🖥️ visionneuse |
| [Archives nationales](https://www.archives-nationales.culture.gouv.fr/) | présentation des fonds | 📄 |
| [Salle des inventaires virtuelle](https://www.siv.archives-nationales.culture.gouv.fr/siv/) | inventaires, Minutier central des notaires de Paris, naturalisations | 🚫 |
| [cadastre.data.gouv.fr](https://cadastre.data.gouv.fr/) | cadastre **actuel** seulement (l'ancien est au département) | 🤖 données ouvertes |
| [IGN, Remonter le temps](https://remonterletemps.ign.fr/) | cartes et photos aériennes anciennes | 🖥️ |
| [Cassini](http://cassini.ehess.fr/) | communes depuis le XVIIIe siècle, anciens noms (en `http`) | 📄 |
| [geo.api.gouv.fr](https://geo.api.gouv.fr/communes?nom=Chalon&fields=nom,code,codeDepartement&limit=2) | communes actuelles | 🤖 |
| [Géocodage Géoplateforme](https://data.geopf.fr/geocodage/search?q=Mairie+Chalon&limit=1) | adresses | 🤖 |
| [cartes.gouv.fr](https://cartes.gouv.fr/explorer-les-cartes/) | cartes | 🖥️ |

```bash
curl -A agent-local 'https://api-lannuaire.service-public.gouv.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?limit=1&where=code_insee_commune%3D%2271076%22%20and%20pivot%20like%20%22mairie%22&select=nom,adresse_courriel,site_internet'
```

### Chercher dans les sites des départements

Les logiciels diffèrent d'un département à l'autre : **pas de forme d'adresse commune**. Sur plusieurs d'entre eux, `robots.txt` exclut `/archive/recherche/*?*`, `/archive/resultats/*?*`, `/archive/*/view:*` (recherche à paramètres et images) ou `/search/` : ne pas les appeler par script. La méthode : lire la page « état civil » quand elle se lit, puis donner à l'humain la commune, le type d'acte et les années.

### Demander un acte

| Acte | Page | Qui obtient la copie intégrale |
| --- | --- | --- |
| Naissance | [F1427](https://www.service-public.gouv.fr/particuliers/vosdroits/F1427) | intéressé, conjoint ou partenaire, ascendants, descendants, professionnels habilités ; tous après 75 ans (ou 25 ans après le décès si plus court) |
| Mariage | [F1432](https://www.service-public.gouv.fr/particuliers/vosdroits/F1432) | mêmes règles ; extrait sans filiation ouvert à tous |
| Décès | [F1444](https://www.service-public.gouv.fr/particuliers/vosdroits/F1444) | toute personne ; décès à l'étranger : Service central d'état civil (Nantes) |

Démarche gratuite : se méfier des intermédiaires payants. Voir la [fiche CNIL](https://www.cnil.fr/fr/les-fichiers-detat-civil).

## 3. Militaire, guerres, distinctions

| Source | Contenu, période | Coût | Accès |
| --- | --- | --- | --- |
| [Mémoire des hommes](https://www.memoiredeshommes.defense.gouv.fr/) | morts pour la France (1914-1918, 1939-1945, Indochine, Algérie…), sépultures, journaux des unités ; [1914-1918](https://www.memoiredeshommes.defense.gouv.fr/conflits-operations/premiere-guerre-mondiale) | gratuit | 📄 pages, 🖥️ recherche |
| [Grand Mémorial](https://www.culture.gouv.fr/rechercher-une-publication-du-ministere-de-la-culture/bases-de-donnees/grand-memorial) ([portail](https://donnees.culture.gouv.fr/grand-memorial)) | moteur sur les matricules indexés de 1914-1918, rouvert fin 2025 n.v. ; tous les départements ne sont pas complets | gratuit | ⛔ portail : redirection JavaScript |
| Registres matricules | voir `departements.md` | gratuit | selon le département |
| [MémorialGenWeb](https://www.memorialgenweb.org/) | monuments aux morts, soldats, résistants, victimes civiles ; bénévole | gratuit | 🚫 |
| [Service historique de la Défense](https://www.servicehistorique.sga.defense.gouv.fr/) | dossiers d'officiers, de marins, de résistants ; consultation sur place ou par courrier | n.v. | ⛔ |
| [CICR, prisonniers de 1914-1918](https://grandeguerre.icrc.org/) | fiches de prisonniers | gratuit | 📄 |
| [Commonwealth War Graves](https://www.cwgc.org/) | morts des forces du Commonwealth, y compris enterrés en France | gratuit | 📄 |
| [Léonore](https://www.leonore.archives-nationales.culture.gouv.fr/ui/) | dossiers de la Légion d'honneur (titulaires morts avant 1977, lacunes) | gratuit | 🖥️ |
| [Ordre de la Libération](https://www.ordredelaliberation.fr/fr/les-compagnons) | Compagnons de la Libération | gratuit | 📄 |

## 4. Naturalisations, optants, bagne, persécutions

| Source | Contenu | Accès |
| --- | --- | --- |
| [Justice.fr, retrouver un décret de naturalisation](https://www.justice.fr/fiche/trouver-decret-naturalisation-publie-journal-officiel) | marche à suivre (Journal officiel, puis Archives nationales) | 📄 |
| [Archives de l'Isère, fiche naturalisation](https://archives.isere.fr/sites/isere-archives-fr/files/inline-files/fiche_naturalisation_2.pdf) | méthode générale | 📄 PDF |
| [Les dénaturalisés de Vichy](https://www.data.gouv.fr/datasets/les-denaturalises-de-vichy) | jeu de données | 🤖 |
| Archives d'Alsace, [site de Colmar](https://archives68.alsace.eu/) | optants de 1871-1873 (aussi aux Archives nationales, BB/31, et au Bulletin des lois) | 📄 |
| [ANOM](https://recherche-anom.culture.gouv.fr/) | dossiers des condamnés au bagne (Guyane, Nouvelle-Calédonie) ; seules les fiches matricules sont en ligne n.v. | ⛔ |
| [Mémorial de la Shoah](https://ressources.memorialdelashoah.org/) | victimes et documents | 🚫 |
| [Arolsen Archives](https://collections.arolsen-archives.org/) | victimes des persécutions nazies | 🖥️ |
| [Yad Vashem](https://www.yadvashem.org/) | victimes de la Shoah | ⛔ |
| [Maitron](https://maitron.fr/) | biographies du mouvement ouvrier | ❔ fermeture préventive du 22/12/2026 au 04/01 |

## 5. Outre-mer

| Source | Contenu | Accès |
| --- | --- | --- |
| [ANOM](https://recherche-anom.culture.gouv.fr/) | état civil des anciennes colonies et de l'outre-mer (années variables selon le territoire, n.v.), Algérie, matricules, bagne ; gratuit sans compte | ⛔ |
| [Archives de Guadeloupe](https://www.archivesguadeloupe.fr/) | archives départementales | 📄 |
| [Patrimoines Martinique](https://www.patrimoines-martinique.org/) | archives territoriales | ⛔ |
| [Archives de Guyane](https://archives.ctguyane.fr/) | inventaires partiels | ❔ |
| [Archives de La Réunion](https://www.departement974.fr/archives-departementales) | portail ; interruptions annoncées en 2026 | 📄 |
| [GHC](https://www.ghcaraibe.org/) | association, généalogie de la Caraïbe | 📄 |
| [AnchouKaj](https://www.anchoukaj.org/) | esclavage et affranchis des Antilles | 📄 |
| [Manioc](https://www.manioc.org/) | bibliothèque numérique Caraïbe et Amazonie | 📄 |

Mayotte, Pacifique, Saint-Pierre-et-Miquelon : voir `departements.md`.

## 6. Presse, livres, savoirs

| Source | Contenu | Accès |
| --- | --- | --- |
| [Gallica](https://gallica.bnf.fr/) | livres, presse, annuaires, Bulletin des lois ; gratuit | ⛔ à la main ; API documentées : [recherche](https://api.bnf.fr/index.php/fr/api-gallica-de-recherche), [images IIIF](https://api.bnf.fr/fr/api-iiif-de-recuperation-des-images-de-gallica) |
| [RetroNews](https://www.retronews.fr/) | presse ancienne (1631 à 1954) ; une large consultation gratuite, outils avancés et contenus éditoriaux sur abonnement ([BnF](https://www.bnf.fr/fr/retronews-le-site-de-presse-de-la-bnf)) | 🚫 |
| [api.bnf.fr](https://api.bnf.fr/) | catalogue des API de la BnF | 📄 réponses irrégulières (délais, erreurs 500) |
| [data.bnf.fr](https://data.bnf.fr/) | notices de personnes et d'œuvres | 🤖 [SPARQL](https://data.bnf.fr/sparql) |
| [Wikidata](https://query.wikidata.org/) | personnes notables seulement | 🤖 SPARQL |
| [data.gouv.fr](https://www.data.gouv.fr/api/1/datasets/?q=morts+pour+la+france&page_size=5) | jeux locaux : morts pour la France, inventaires de registres | 🤖 |
| [POP](https://pop.culture.gouv.fr/) | bases du patrimoine | 📄 |

```bash
curl -A agent-local -G 'https://www.data.gouv.fr/api/1/datasets/' --data-urlencode 'q=morts pour la france' -d page_size=5
curl -A agent-local 'https://data.bnf.fr/sparql?query=SELECT%20*%20WHERE%20%7B%3Fs%20%3Fp%20%3Fo%7D%20LIMIT%201&format=application%2Fsparql-results%2Bjson'
curl -A agent-local -H 'Accept: application/sparql-results+json' 'https://query.wikidata.org/sparql?query=SELECT%20%3Fb%20WHERE%7Bwd%3AQ535%20wdt%3AP569%20%3Fb%7D'
```

Recherche Gallica documentée mais **non testée avec succès** (403) :
`https://gallica.bnf.fr/SRU?version=1.2&operation=searchRetrieve&query=gallica%20all%20%22genealogie%22&maximumRecords=1`

## 7. Portails et entraide : la partie gratuite

| Source | Gratuit | Payant | Accès |
| --- | --- | --- | --- |
| [FamilySearch](https://www.familysearch.org/) | tout, avec compte gratuit ; certaines images réservées à leurs centres n.v. | rien | ⛔ ; [programme développeurs](https://www.familysearch.org/developers/) sur inscription n.v. |
| [Geneanet](https://www.geneanet.org/) | arbres, relevés collaboratifs, registres déposés, avec compte n.v. | options avancées | ⛔ ; ses conditions interdisent les outils automatiques |
| [Filae](https://www.filae.com/) | recherche dans les index n.v. | consultation des actes indexés n.v. | 📄 accueil, pas d'API connue |
| [FranceGenWeb](https://www.francegenweb.org/), [MairesGenWeb](https://www.francegenweb.org/mairesgenweb/) | relevés et entraide bénévoles | rien | 🚫 |
| [Généabank](https://www.geneabank.org/) | relevés d'associations, par points | adhésion à une association n.v. | 📄 |
| [Geneawiki](https://fr.geneawiki.com/) | fiches par commune et par fonds : utile pour savoir où est un document | rien | ⛔ |
| [Revue française de généalogie](https://www.rfgenealogie.com/) | actualité des mises en ligne et des fermetures | en partie | 🚫 |
| [WikiTree](https://www.wikitree.com/) | arbre collaboratif (indices, pas preuves) | rien | 🤖 [API](https://github.com/wikitree/wikitree-api), débit limité |
| [MyHeritage](https://www.myheritage.fr/), [Ancestry](https://www.ancestry.fr/) | peu | l'essentiel | à l'humain |

```bash
curl -A agent-local 'https://api.wikitree.com/api.php?action=getProfile&key=Clemens-1&fields=Name,BirthDate'
```

La requête WikiTree a répondu « Limit exceeded » lors d'un contrôle : format de réponse n.v.

## 8. Pays voisins et international

| Source | Contenu | Accès |
| --- | --- | --- |
| [AGATHA, Archives de l'État en Belgique](https://agatha.arch.be/en/) | registres paroissiaux, état civil ; gratuit | 📄, 🖥️ images |
| [Archives cantonales vaudoises](https://www.vd.ch/etat-droit-finances/archives-cantonales) | paroisses et état civil anciens en ligne n.v. | 📄, 🖥️ images |
| [Valais, conseils aux généalogistes](https://www.vs.ch/web/culture/conseils-aux-genealogistes) | où sont les registres | 📄 |
| [Archives d'État de Genève](https://www.ge.ch/organisation/archives-etat-geneve) | état civil et paroisses ; contenu en ligne n.v. | 📄 |
| [CGAEB Jura](https://cgaeb-jura.ch/actes/) | relevés bénévoles du Jura suisse | 📄 |
| Neuchâtel, Bâle | services d'archives cantonaux | ❔ adresses non jointes |
| [Archives d'État de Turin](https://archiviodistatotorino.cultura.gov.it/) | fonds sardes (Savoie, Nice) | 🚫 |
| [Antenati](https://antenati.cultura.gov.it/) | Italie, état civil | ⛔ |
| [Matricula](https://data.matricula-online.eu/) | registres paroissiaux d'Europe centrale | 🚫 |
| [Geneteka](https://geneteka.genealodzy.pl/) | Pologne et voisins | 📄 |
| [FreeBMD](https://www.freebmd.org.uk/) | Angleterre et pays de Galles, index | 📄 |
| [The National Archives](https://www.nationalarchives.gov.uk/) | Royaume-Uni, en partie payant | 📄 |
| [ScotlandsPeople](https://www.scotlandspeople.gov.uk/) | Écosse, payant à l'acte | 📄 |
| [IrishGenealogy](https://www.irishgenealogy.ie/) | Irlande | ⛔ |
| [Ellis Island](https://www.statueofliberty.org/arrival-search/) | arrivées à New York | 📄 |
| [JewishGen](https://www.jewishgen.org/) | généalogie juive, compte | 📄 |
| [Find a Grave](https://www.findagrave.com/) | tombes | ⛔ |

Non joints (❔), à retrouver par un moteur de recherche : PARES (Espagne), archives diocésaines, archives du ministère des Affaires étrangères.
