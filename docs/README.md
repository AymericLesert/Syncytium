# La documentation de Syncytium — le plan

*Cette page est le plan de la documentation du dépôt : son arborescence, et
l'état de chaque document. Elle se lit dans GitHub et s'embarque avec le
Syncytium déployé (D1515). Elle est tenue à jour à chaque chapitre déplacé
(le rang 10 du chantier de la documentation, D1520–D1521). En proposition,
écrite le 28/10/2026 avec l'arborescence encore vide.*

## Comment lire

- **Vous découvrez Syncytium** : commencez par la [présentation](presentation/),
  qui déplie une application complète à partir de vingt-neuf lignes de
  configuration, puis suivez son menu.
- **Vous écrivez une configuration** : [Syncytium](syncytium/) décrit ce qui
  est, chapitre par chapitre, avec l'organisation recommandée et des exemples.
- **Vous cherchez un cas complet** : les [cas d'usage](cas-d-usage/) donnent
  cinq configurations entières, le besoin qui les a produites et les documents
  qui en sortent.
- **Vous voulez comprendre pourquoi** : l'[histoire](histoire/) porte le
  cheminement, les décisions une à une et le journal des échanges.

## L'arborescence

Un dossier par chapitre, un fichier ou un sous-dossier par sous-chapitre, un
`README.md` dans chaque dossier ; aucun document au-delà d'un millier de
lignes ; les renvois sont relatifs (D1520).

```text
docs/
├── README.md              ce plan
├── presentation/          partie 0 : le tiny déplié clé par clé, le menu de la documentation
├── histoire/              partie 2 : ce qui a été
│   ├── README.md          le résumé du cheminement, juin → octobre 2026
│   ├── plan.md            le plan de la conception : les domaines, les rangs, les étapes, les chapitres (D1660)
│   ├── collaboration.md   la collaboration : les échanges, l'organisation, l'enrichissement mutuel, les posts (D1664)
│   ├── genese.md          la genèse : le SGBD de 1994 et son dictionnaire texte, la collection d'étiquettes de 1995, les écritures professionnelles, le classeur de 2016 (D1781, D1782)
│   ├── genese/            les pièces de la genèse : les deux PDF de 1994, le dictionnaire et le programme de création de 1995
│   ├── decisions/         une décision par fichier, un sous-dossier par famille, l'index généré
│   ├── questions.md       les questions ouvertes et closes
│   ├── journal/           le journal des échanges, un fichier par mois
│   ├── conception/        le narratif de la conception, découpé
│   └── chantier-documentation.md   le chantier de la documentation générée, ses dix rangs
├── syncytium/             partie 3 : ce qui est
│   ├── README.md          Syncytium, les dix piliers, l'organisation recommandée de la configuration
│   ├── glossaire.md
│   ├── 01-configuration/  la syntaxe, les mécanismes, l'arbre, les défauts du socle
│   ├── 02-modele/         l'entité, les champs, la vie d'un enregistrement, les types, les liens
│   ├── 03-langage/        le langage d'expression : la grammaire, le nul, les fonctions, les agrégats
│   ├── 04-composants/     le catalogue des composants graphiques
│   ├── 05-connecteurs/    les connecteurs et leurs contrats
│   ├── 06-operations/     les opérations du socle, leur degré, leur relecture
│   ├── 07-securite/       la sécurité et les droits
│   ├── 08-migration/      la migration : la reprise, la migration de version, la rétro-conception
│   ├── 09-moteur/         le fonctionnement du moteur : le démarrage d'une version, l'ingestion, ce qui tourne
│   ├── 10-administration/ l'administration, l'exploitation, la télémétrie
│   ├── 12-documentation/  la documentation que Syncytium génère
│   └── outils.md          les outils du dépôt
├── cas-d-usage/           partie 4 : les cinq cas, chacun avec sa configuration et ses documents
└── etudes/                partie 5 : les études comparatives, datées
```

La configuration des cas vit dans [`../examples/`](../examples/), les outils
dans [`../tools/`](../tools/).

La liste des décisions d'un chapitre, que son README écrit, se recalcule à chaque
relecture de sa famille :

```bash
python tools/decisions.py docs/conception.md --numeros <famille>
```

## L'avancement des quinze chapitres

Un chapitre par famille de décisions (D1526) ; le chapitre 9, le fonctionnement du moteur, ajouté le 07/11/2026 (D1784–D1785), a fait glisser les suivants d'un rang. Avant d'être réorganisé, un
chapitre est *lu* : la classification de sa famille relue, les décisions
amendées ou remplacées confrontées à son texte, ses marques « en
proposition » soldées (D1521) ; puis il est *réorganisé* : déplacé, découpé,
ses renvois réécrits ; puis il est *réécrit*, didactique, illustré, en
phrases courtes (D1542–D1543), ce que la colonne de la réorganisation
note à sa suite. Les deux colonnes disent « — », « en cours » ou
« fait le JJ/MM/AAAA ».

Les chapitres 1 à 8, faits dans ces trois temps, sont repris dans la
compétence `doc-coauthoring`, du temps 4 au temps 7 (D2189) : la relecture
de l'auteur, avec ses commentaires et ses compléments, la réécriture du
chapitre, sa validation, le lecteur tiers. Un chapitre à la fois ; la
reprise se note à la suite de la réorganisation, et la table des points
porte les fichiers du chapitre que l'auteur relit.

| # | Le chapitre | Les documents d'aujourd'hui | La destination | La lecture | La réorganisation |
|---|---|---|---|---|---|
| 1 | **La configuration et son écriture** | `configuration.md` | `syncytium/01-configuration/` | fait le 29/10/2026 (13 points, D1528–D1540) | fait le 29/10/2026 (six fichiers, D1541) ; réécrite le 29/10/2026 (D1542–D1544), illustrée le 08/11/2026 (D1854, validée D1862) ; la dépréciation d'un élément ajoutée le 10/11/2026 (D1874, D1875), relue avec le chapitre (D2200) ; reprise du temps 4 au temps 7 de la compétence (D2189) : la relecture de l'auteur en cours depuis le 28/11/2026 (D2197) : le README validé, sans remarque (D2198), `02-mecanismes.md` aussi (D2199), puis le chapitre entier (D2200) : les six fichiers sont validés le 28/11/2026, aucune remarque, rien à réécrire ; le lecteur tiers à faire |
| 2 | **Le modèle et les types** | `entity.md`, `types.md` | `syncytium/02-modele/` | fait le 30/10/2026 (25 points, D1549–D1560) | fait le 30/10/2026 (huit fichiers, D1561) ; réécrite le 30/10/2026 (D1562, les définitions), illustrée le 08/11/2026 (D1855, D1859, validée D1862) ; la dépréciation d'un élément ajoutée le 10/11/2026 (D1874, D1875), à relire ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 3 | **Le langage d'expression** | le registre ; `syncytium/02-modele/types.md` (la signature des types) ; `syncytium/01-configuration/mecanismes.md` §2.7 | `syncytium/03-langage/` | fait le 31/10/2026 (13 points, D1565–D1584) | fait le 31/10/2026 (quatre fichiers, D1586) ; réécrite le 31/10/2026 ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 4 | **Les surfaces et les composants** | `composants.md` | `syncytium/04-composants/` | fait le 01/11/2026 (21 points, D1593–D1645) | fait le 01/11/2026 (sept fichiers, D1646) ; réécrite le 01/11/2026, relue (D1647–D1656), illustrée le 08/11/2026 (D1856, D1860, validée D1862) ; la dépréciation d'un élément ajoutée le 10/11/2026 (D1874, D1875), à relire ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 5 | **Les connecteurs** | `connectors.md` | `syncytium/05-connecteurs/` | faite le 02/11/2026 (18 points, D1707–D1729) | faite le 02/11/2026 (sept fichiers, D1730) ; réécrite le 02/11/2026 (D1731–D1737), relue le 05/11/2026 (D1780), illustrée le 08/11/2026 (D1857, validée D1862) ; la dépréciation d'une classe de connecteur ajoutée le 10/11/2026 (D1876), à relire ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 6 | **Les opérations** | `hooks.md` §3, le registre — les tâches, D53, D54, D87, D88, D106 (D1689) | `syncytium/06-operations/` | faite le 05/11/2026 (16 points, D1739–D1761) | faite le 05/11/2026 (huit fichiers, D1762) ; réécrite le 05/11/2026 (D1763–D1769), relue le 05/11/2026 (D1770–D1779), illustrée le 08/11/2026 (D1858, D1861, validée D1862) ; la dépréciation d'un élément ajoutée le 10/11/2026 (D1874, D1875), à relire ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 7 | **Les droits et la sécurité** | `rights.md`, `security.md` | `syncytium/07-securite/` | faite le 07/11/2026 (14 points, D1783–D1823) | faite le 07/11/2026 (dix fichiers, D1824) ; réécrite le 07/11/2026 (D1825–D1833), relue le 08/11/2026 (D1834–D1853) ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 8 | **La migration** | `mapping.md`, `migration.md` | `syncytium/08-migration/` | faite le 19/11/2026 (19 points, D1863–D2023) | faite le 20/11/2026 (dix fichiers, D2033), validée (D2035) ; réécrite le 20/11/2026 (D2036–D2056), relue par l'auteur du 21 au 22/11/2026, fichier par fichier (D2057–D2103) ; la rétro-conception lue dans les grands principes, sa section redécoupée et relue (D2107–D2126) ; à reprendre du temps 4 au temps 7 de la compétence (D2189) |
| 9 | **Le fonctionnement du moteur** | `administration.md`, « Reçu du chapitre 7 » et « Reçu du chapitre 8 », vidés de ce qui relevait du moteur ; `migration.md`, l'exécution d'un passage ; le registre — le démarrage d'une version, l'exécution d'un passage, le mécanisme de la migration de version (D1784, D1824, D1879–D1881, D1920, D1928, D1952, D1954, D1955, D1966, D1974, D1977–D1979, D1993) | `syncytium/09-moteur/` | faite du 23/11/2026 au 28/11/2026 : le mode à l'essai, le texte d'abord (D2128) — la famille constituée et la vision globale (D2129), six arbitrages présentés, un septième le 28/11/2026 (D2138), clos (D2139) ; l'auteur relit fichier par fichier : le README et `02-ingestion.md` relus le 28/11/2026, quatre remarques (D2134), validés le même jour (D2152) ; cinq remarques sur `03-migration.md` le 28/11/2026 (D2136–D2141), le fichier validé le même jour (D2142), ses termes unifiés (D2145) ; deux remarques et un complément sur `04-passage.md` (D2142–D2144, D2146–D2149), le fichier validé le même jour (D2151) ; `05-suivi.md` validé le 28/11/2026, sans remarque (D2153) ; les remarques de l'auteur sur `06-demarrage.md` et un complément à `02-ingestion.md`, le dossier interne (D2154), ses deux réponses — la compétence complète le refus du clair, un reverse proxy partout (D2155), le fichier validé le même jour (D2156) ; `07-secrets.md` validé le 28/11/2026 (D2157) ; dans `08-disponibilite.md`, « Les frontières d'extension » réécrites à sa demande, et le traitement en masse énoncé au README (D2158), avec la taille du lot, déclarée par entité (D2159, D2160), `08-disponibilite.md` validé le même jour (D2161) : les huit fichiers sont validés ; cinq manques ouverts par la relecture, ajoutés aux arbitrages (D2162) ; les arbitrages 1 et 4 tranchés — la faible affluence, un seul compte de secours (D2163) ; les arbitrages 3, 5 et 6 clos, le 1 précisé, le 2 repris par l'auteur (D2164), le statut `sandbox` effacé (D2165), l'origine d'une beta nommée par `from:` (D2166), `versions/beta/` utilise la sandbox (D2167), l'arbitrage 2 clos et reporté dans seize fichiers (D2168), ses lectures et les clés de la faible affluence validées (D2169) ; les sept manques, points 8 à 14, présentés (D2170), six tranchés et reportés (D2171), la clé `lot_size:` nommée (D2172) et son défaut dit (D2173) : les quatorze points de la page sont clos ; `proxy:` — `external` ou `embedded` —, `data:` et `volume:` nommés (D2174), leur lecture validée (D2175) ; un quinzième point posé, `history:` sous `quiet:` (D2176), renommée `window:` ; `from:` par défaut, `release_notes:` (D2177) ; le bloc `low_traffic:` et le créneau le moins fréquenté (D2178), `window:` à `1w` par défaut (D2179) : les quinze points de la page sont clos ; à la copie d'un environnement, le détail des anomalies n'est pas copié (D2180) ; la relecture finie, le chapitre réécrit, sept fichiers sur huit, et la page des arbitrages retirée (D2181) | faite le 23/11/2026 (huit fichiers, D2130), écrite d'un trait dans la forme réécrite ; relue par l'auteur le 28/11/2026 (D2134–D2180) ; réécrite le 28/11/2026 (D2181) ; en validation depuis le 28/11/2026 : le README et `02-ingestion.md` validés (D2182) ; `03-migration.md` (D2183) ; `04-passage.md` (D2184) ; `05-suivi.md` (D2185) ; une question sur `06-demarrage.md`, trois secours et non quatre (D2186) ; `06-demarrage.md` (D2187) ; `07-secrets.md` (D2188) ; lu par un lecteur tiers le 28/11/2026, les défauts de forme corrigés, deux questions de sens à l'auteur (D2190) ; relu par un lecteur neuf, quatorze réponses justes, une troisième question de sens (D2191) ; la première tranchée, le bris de glace d'abord (D2192), la deuxième aussi, les lots d'écriture d'un passage (D2193), et la troisième, la version quittée déplacée en `forbidden` (D2194) ; le chapitre validé par l'auteur le 28/11/2026 (D2195), les quatre fichiers rouverts nommément (D2196) : les sept temps sont faits, le chapitre est clos |
| 10 | **L'administration et l'exploitation** | `administration.md`, le registre — la supervision des tâches, D56, D61, D62 (D1689) ; `migration.md` — le détail du module `_migration` et sa facette documentation, quand le moteur et son fonctionnement l'auront fait apparaître (D2010) ; D181–D184, le stock de reprise à statuts, à trancher face au refusé non enregistré et à l'anomalie datée, D1032 et D1059 (D2018) ; la commande `syncytium retro`, à compléter à l'implémentation (D2030) ; le cadre commun des commandes de `syncytium` et leur liste (D2098) | `syncytium/10-administration/` | — | — |
| 11 | **La télémétrie** | `telemetry.md` | `syncytium/10-administration/telemetrie.md` | — | — |
| 12 | **La documentation** | `documentation.md` | `syncytium/12-documentation/` ; `histoire/chantier-documentation.md` | — | — |
| 13 | **Les API et les échanges** | `documentation.md` §10 et §27 | `syncytium/12-documentation/developpeur.md` | — | — |
| 14 | **Les cas d'usage** | `../usecases/*.md` | `cas-d-usage/` (partie 4) | — | — |
| 15 | **La méthode et le projet** | `conception.md`, `../README.md` | `syncytium/README.md`, `histoire/` (parties 0 et 2) | — | — |

**Les hooks n'ont pas de chapitre** (D1673) : `hooks.md` est dissous (D1762).
Le mécanisme et la déclaration dans la configuration vont au chapitre 1,
chaque famille à la fin de son chapitre — les types et leurs méthodes au 2
(D1674, D1702), les composants au 4, les connecteurs
au 5, les opérations au 6.
La lecture de `hooks.md` (17 points, D1657) est faite (D1667–D1691) ;
la distribution l'est aussi, validée chapitre par chapitre : le mécanisme
au chapitre 1 (D1692, D1697), le type et ses méthodes au chapitre 2
(D1698, D1704), le composant au chapitre 4 (D1705, D1706). Le connecteur
est au chapitre 5 (D1730), l'opération au chapitre 6 (D1762), où
`hooks.md` s'est dissous.

## Les points de la lecture en cours

Le chapitre 1, la configuration et son écriture — repris dans la compétence
`doc-coauthoring`, du temps 4 au temps 7 (D2189) : l'auteur relit les
chapitres 1 à 8, faits dans les trois temps, avec ses commentaires et ses
compléments ; chaque chapitre se réécrit, il le valide, un lecteur tiers le
lit en dernier (D2133). Un chapitre à la fois : l'auteur a ouvert la
relecture du chapitre 1 le 28/11/2026 (D2197). Sa vision
globale (D1787) : la forme de la configuration d'abord — sa nature, puis les
mécanismes qui reviennent partout (1–2) ; vient l'arbre des fichiers, du
projet à ce qu'une version porte (3–4) ; puis ce que le socle décide et ce
que le moteur refuse — l'inventaire des défauts, les cascades et l'ingestion
(5–6). Les points sont les six fichiers du chapitre, que l'auteur relit un à
un ; l'état dit « à traiter », « présenté » ou « clos (Dnnnn) ». Pour un
fichier, la lecture dit où en est sa relecture (D2150) : « à lire », « en
relecture », « relu », « réécrit » ou « validé ». Le tableau de bord lit
cette table, et montre les fichiers avec leur statut de lecture. Le
chapitre 9, validé et clos (D2195), a quitté la table : sa ligne
d'avancement et les décisions D2134 à D2195 gardent ses vingt-trois points.

| # | Le point | L'état | La lecture |
|---|---|---|---|
| 1 | **Le README** : la nature de la configuration — du YAML et rien d'autre, de petits fichiers, deux langues, une description partout, le dépôt du client, le core en tête, les règles d'écriture face à YAML et celles des exemples —, le sommaire du chapitre, les décisions | clos (D2198) | validé le 28/11/2026, sans remarque |
| 2 | **`02-mecanismes.md`, les mécanismes transverses** : la référence de fichier `~{…}`, le pattern, le cumul de fichiers sous une carte, les variables `${…}`, la marque `*`, l'adressage logique, le langage d'expression dans les valeurs, la forme courte et le bloc — les groupes de champs —, les deux formes d'une collection, les défauts du poste informatique, la liste à un seul élément (D90–D92, D321, D356, D363, D806, D944, D956, D968, D1113, D1114, D1273, D1279, D1280, D1440, D2085) | clos (D2199) | validé le 28/11/2026, sans remarque |
| 3 | **`03-arbre.md`, l'arbre** : `syncytium.yml`, le projet — `from:`, `language:`, `confidentiality:`, `visibility:` et `promotional:`, le projet nommé, `resources:`, `description:` — ; `environments/` et les clés d'un environnement ; `versions/`, le cycle de vie en dossiers ; `version.yml`, l'entrée de la version, et ses langues (D325, D342, D765–D767, D805, D1869) | clos (D2200) | validé le 28/11/2026, sans remarque ; la validation couvre, au § 3.3, la dépréciation d'une version, écrite le 10/11/2026 (D1874) |
| 4 | **`04-version.md`, la version — ce qu'elle porte** : `settings.yml` — les types et les dérivés, la cascade, la règle des paramètres, la règle des défauts — ; `groups.yml` ; le module et `menu.yml` ; l'entité, les champs, les surfaces ; `hooks/` — la chaîne à deux étages, la fiche du hook, la description, les traces codifiées, ce qu'un hook ne contourne pas — ; `migration/` (D359, D360, D414, D416, D765, D991–D993, D1175, D1237, D1535) | clos (D2200) | validé le 28/11/2026, sans remarque |
| 5 | **`05-defauts.md`, l'inventaire des défauts du socle** : les décisions de l'inventaire, le bloc `rgpd:` des settings, ce qui reste hors de l'inventaire (D588, D1175, D1323) | clos (D2200) | validé le 28/11/2026, sans remarque |
| 6 | **`06-regles.md`, les règles** : les cascades — le plus proche l'emporte —, l'ingestion — ce qui est refusé | clos (D2200) | validé le 28/11/2026, sans remarque ; la validation couvre le secret en clair, sorti des erreurs d'ingestion (D2197) |
