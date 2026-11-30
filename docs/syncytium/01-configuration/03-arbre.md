# 3. L'arbre

Une configuration est un arbre de fichiers. Il part d'un seul fichier,
`syncytium.yml`, et descend jusqu'aux champs d'une entité. Chaque lien de
l'arbre s'écrit : rien ne se déduit de l'arborescence, et un fichier
qu'aucune clé ne cite est un orphelin (D765–D767, D805).

Voici l'arbre de l'entrepôt (le cas 5, `examples/05_entrepot/`) :

```text
syncytium.yml                        # le projet — language:, confidentiality:, environments:, versions:
resources/                           # les images, logos, documents invariants
environments/
├── environments.yml                 # <nom>: ~{…} — la liste des environnements
├── production/
│   ├── production.yml               # description, listen:, storage:, logging:, cleanup:, connectors:,
│   │                                # settings:, documentation:, dataset:, security_advisories: ; passive.yml : replication:
│   ├── connectors.yml               # les connecteurs de l'environnement
│   ├── logging.yml                  # la journalisation
│   ├── cleanup.yml                  # le nettoyage des fichiers — les règles de rétention
└── staging/ …
versions/
├── versions.yml                     # <statut>: ~{…} — beta, preproduction, production, deprecated, forbidden
├── beta/
│   ├── beta.yml                     # environment: staging ; versions: [le pattern]
│   └── v1.0.0.0/
│       ├── version.yml              # version, release_notes, settings:, groups:, allow:, migrations:, modules:, hooks:
│       ├── settings.yml             # la maison des types et des réglages
│       ├── groups.yml               # les groupes
│       ├── resources/               # les documents, images, logos versionnables
│       ├── <module>/
│       │   ├── <module>.yml         # name, description, allow:, entities:, menu:, dashboards, resources:
│       │   ├── resources/           # les documents, images, logos attachés au module
│       │   └── <entité>/
│       │       ├── <entité>.yml     # l'en-tête : name, identity, inheritance, history, fields:, validation:, gui:
│       │       ├── fields.yml       # les champs ; les groupes (title:, fields:)
│       │       ├── <groupe>.yml     # les champs d'un groupe, référencés par fields: ~{<groupe>.yml}
│       │       └── gui.yml          # les surfaces (lists, forms, summary, widgets…)
│       ├── hooks/                   # hooks.yml → les familles → les fiches
│       └── migration/               # la migration : migration.yml, sources/, mapping/, exchange/
└── production/ …
```

Ce chapitre descend les quatre premiers étages : le projet, les
environnements, les versions, l'entrée d'une version. Ce que la version
contient est dans [04-version.md](04-version.md). Les décisions qui fondent
l'arbre : D346 et D1529 pour `resources/`, D603 et D617 pour les
connecteurs, D343 et D830 pour la journalisation, D1073 pour le
nettoyage, D414 pour les groupes, D803 et D1530 pour les ressources
versionnées et celles du module, D1279–D1280 pour les groupes de champs.

## Le sommaire

- [3.1 `syncytium.yml` — le projet](#31-syncytiumyml--le-projet)
  - [`from:` — le core, et l'amorçage](#from--le-core-et-lamorçage)
  - [`language:` — la langue technique](#language--la-langue-technique)
  - [`confidentiality:` — les profils de confidentialité](#confidentiality--les-profils-de-confidentialité)
  - [`visibility:` et `promotional:` — ce qui se lit sans compte](#visibility-et-promotional--ce-qui-se-lit-sans-compte)
  - [`author:`, `contact:`, `copyright:` — le projet nommé](#author-contact-copyright--le-projet-nommé)
  - [`home:` — la page d'accueil](#home--la-page-daccueil)
  - [`resources:` — les ressources, à trois étages](#resources--les-ressources-à-trois-étages)
  - [`description:` — en ligne ou par fichier](#description--en-ligne-ou-par-fichier)
- [3.2 `environments/` — la configuration technique commune (D325, D342)](#32-environments--la-configuration-technique-commune-d325-d342)
  - [Les clés d'un environnement](#les-clés-dun-environnement)
- [3.3 `versions/` — le cycle de vie en dossiers](#33-versions--le-cycle-de-vie-en-dossiers)
- [3.4 `version.yml` — l'entrée de la version](#34-versionyml--lentrée-de-la-version)
  - [Les langues de la version](#les-langues-de-la-version)
  - [Une langue que le core ne porte pas](#une-langue-que-le-core-ne-porte-pas)

## 3.1 `syncytium.yml` — le projet

Le fichier d'entrée dit ce qui vaut pour toute l'application, hors des
versions : qui elle est, dans quelle langue elle parle au technicien, ce
qui se lit sans compte, où sont ses environnements et ses versions.

L'entrepôt l'écrit ainsi :

```yaml
# Le format de la configuration
# La version de la grammaire que parle ce projet : un moteur qui ne la connaît pas refuse le projet à la lecture de
# cette seule ligne ; un format plus ancien est converti à l'ingestion.
from: Syncytium-1.0

# Le nom du projet
name: entrepot

# La langue technique de l'instance
# Celle des journaux, des traces et des erreurs techniques, parmi les langues du core ou une langue que le projet
# apporte ; elle ne change plus.
language: fr

# La description du projet
description: L'entrepôt de données de l'entreprise — les données de Cegid PMI standardisées, harmonisées et fiabilisées

# Le concepteur
# Celui qui a conçu l'entrepôt ; la documentation le nomme.
author: Aymeric Lesert

# Le contact
# L'adresse des demandes d'évolution et des questions sur l'application, hors de l'application.
contact: entrepot@entreprise.example

# Les droits d'auteur
# Le titulaire des droits sur la configuration de l'entrepôt.
copyright: © 2026 L'entreprise

# La promotionnelle
# L'entrepôt est un miroir interne de l'ERP : il n'a pas de documentation promotionnelle et n'en aura pas.
promotional: false

# La page d'accueil
# Globale, hors des versions : la présentation de l'entrepôt et la mention d'information du RGPD, ancrée là.
home: ~{documentation/home.md}

# Les profils de confidentialité
# Un niveau et les groupes qui voient le champ, nommés une fois et référencés au champ ; chaque profil porte son
# niveau (level) et ses groupes (groups) : confidentiality: financier.
confidentiality:

  # Le profil financier
  # Les prix de revient, les prix d'achat, les valeurs de stock, le bancaire.
  financier:
    level: protected
    groups: [achats, direction]

  # Le profil de la direction
  # Les marges, les commissions.
  direction:
    level: protected
    groups: direction

  # Le profil commercial
  # Les conditions commerciales.
  commercial:
    level: protected
    groups: [commercial, direction]

# Les environnements d'exécution
# Chaque environnement porte le storage de l'application, ses connecteurs, sa journalisation et son nettoyage ; rien ne
# se déduit de l'arborescence, la déclaration fait foi.
environments: ~{environments/environments.yml}

# Les versions de l'application
# Le statut d'une version est son dossier : beta sur le staging, production sur la production.
versions: ~{versions/versions.yml}
```

L'entrepôt n'écrit pas deux clés que le projet accepte encore,
`visibility:` et `resources:` : elles sont décrites plus bas.

### `from:` — le core, et l'amorçage

`from:` est la première clé. Elle nomme le core de Syncytium qui
interprète la description et génère sa documentation (D1083, D1361).
Cette version du format sert à un utilitaire, hors du moteur :
`syncytium init` lit la clé, récupère le core, ingère la configuration,
crée l'instance, et met à disposition la suite d'outils qui facilitera
l'exploitation du projet (D1358, D1360). Le détail est au guide
d'exploitation ([documentation.md](../../documentation.md) §17).

Le mot `from:` a un seul sens, l'origine, en quatre places (D1086, D1985) :

- au projet, le modèle Syncytium dont la configuration parle la langue ;
- dans une migration, la base d'origine, vers la destination qu'elle met
  à jour ;
- dans une version `beta`, la version d'origine, dont la base est
  copiée dans la sandbox (D2166) ;
- sur un champ renommé, l'ancien nom, `from: abrege` (D1985).

### `language:` — la langue technique

`language:` est la langue des journaux, des traces et du catalogue des
erreurs techniques (D1460, D1531). Elle est l'une des langues du core,
l'anglais ou le français selon le mode d'installation de Syncytium, ou
une langue que le projet apporte (D1465) : la langue n'est pas un hook
(D1671). Elle vaut pour l'instance entière et ne change plus : hors des
versions, à la racine, la clé est immuable (D1532).
Le concepteur l'écrit, et `syncytium init` la vérifie (D2080).

### `confidentiality:` — les profils de confidentialité

Un profil nomme une fois le niveau (D25) et les groupes qui voient (D26).
Le champ le cite par son nom, `confidentiality: financier`, la forme
courte ; la forme longue, `confidentiality: { level: , groups: [..] }`,
s'écrit au champ sans profil (D1798). Un profil ne porte jamais le nom
d'un niveau, `public`, `protected`, `private` : la forme courte se lit
sans confusion (D1799). Les profils ne sont pas des
settings : ils vivent ici, hors des versions, à la racine du projet
(D885, D1536).

### `visibility:` et `promotional:` — ce qui se lit sans compte

`visibility:` dit ce qui se lit sans aucun compte (D1151, D1498) :

- `private` : rien ;
- `promotional` : la plaquette seule, construite par défaut et mise à
  disposition (D1150) ; c'est le défaut ;
- `public` : toute la documentation en mode public, sans donnée ni rien
  de confidentiel.

`promotional:` dit si la plaquette existe (D1511–D1513) : `true` par
défaut ; `false`, l'application n'a pas de promotionnelle et n'en aura
pas. Avec `promotional: false`, une visibilité `promotional`, écrite ou
laissée à son défaut, passe à `private`, et l'ingestion le dit par une
alerte (D1528).

### `author:`, `contact:`, `copyright:` — le projet nommé

Trois clés disent qui a conçu l'application, à qui s'adresser, et à qui
appartient la configuration :

- `author:` : le concepteur, celui qui a conçu l'application (D1153) ;
- `contact:` : l'adresse qui reçoit les demandes d'évolution (D1153) ;
- `copyright:` : le titulaire des droits d'auteur de la configuration
  (D1355).

La page des versions les reprend, avec les auteurs de chaque version et
les droits de chaque ressource ([documentation.md](../../documentation.md)
§26).

### `home:` — la page d'accueil

`home:` nomme la page d'accueil de l'application : un fichier Markdown,
que la clé cite par `~{…}`. Les autres textes de la documentation sont
versionnés avec la configuration. La page d'accueil ne l'est pas : elle
est présente sur l'application de façon globale, et vit donc au projet,
hors des versions (D1156, D1164). L'entrepôt y range sa présentation et
la mention d'information du RGPD.

### `resources:` — les ressources, à trois étages

Une application a ses images, ses logos, ses documents. Selon ce qu'ils
accompagnent, ils se rangent à l'un de trois étages : trois dossiers
`resources/` les portent (D1529, D1530) :

- à la racine, les images, les logos et les documents invariants ;
- dans la version, ceux qui se versionnent (D803) ;
- dans le module, ceux qui lui sont attachés.

Chaque étage se déclare par la même clé et la même fiche, `name`,
`description`, `file`, `credit` (D1384, D2080) ; par le
nom, le plus proche l'emporte, le module, puis la version, puis la
racine.

Toute image et toute icône passe par les ressources (D1625). La
configuration cite l'identifiant de la ressource, `icon: bronze` ou
`picture: logo`. Le fichier ne s'écrit qu'une fois, en `~{…}`, dans la
fiche de la ressource. L'identifiant est le nom de la fiche, cherché du
plus proche au plus lointain, puis parmi les ressources que Syncytium
fournit ; un identifiant inconnu est une erreur d'ingestion (D1626) :

```yaml
# Les icônes du projet
icones:

  # L'icône du niveau d'entrée
  bronze:
    name: bronze

    # Le fichier que la ressource représente
    file: ~{icones/bronze.png}

    # Les dimensions hors de l'affichage standard, par format d'écran
    size:
      pc: 32px
      smartphone[portrait]: 24px
```

Une ressource décrit sa dimension par format d'écran, quand elle sort de
l'affichage standard ; le `size:` du composant qui l'affiche la surcharge
(D1627). Sans `size:`, ni dans la ressource ni au composant, la taille
est celle que le socle donne au composant (D1629).

### `description:` — en ligne ou par fichier

`description:` prend le texte en ligne ou un fichier, `description:
~{README.md}` dans la banque (D810, D1082). Aucun fichier du projet
n'échappe aux références `~{…}` : un fichier qu'aucune clé ne cite est
un orphelin.

## 3.2 `environments/` — la configuration technique commune (D325, D342)

Un environnement porte ce qui est commun à toutes les versions mais
propre à un lieu d'exécution : les connecteurs, les journaux, les
réglages techniques, la documentation. Il y en a trois sortes (D339,
D2168) :

- `staging`, le test. C'est la sandbox des versions `beta` :
  l'environnement que le statut `beta` désigne fonctionne en sandbox,
  quel que soit son nom (D907, D2165, D2168). Une préproduction est
  un environnement de cette sorte : le concepteur la déclare comme un
  staging. Elle a son propre statut de versions, `preproduction`, et
  fonctionne en sandbox, sur une copie de la base de production
  (D2234, D2237, D2238) ;
- `production`, la production active ;
- `passive`, la production passive du PCA-PRA.

Chaque environnement a son dossier. Son nom est la clé qui le référence
dans `environments.yml` (D1088).

```yaml
# La production
production: ~{production/production.yml}

# Le staging
staging: ~{staging/staging.yml}
```

```yaml
# La description de l'environnement de production
description: ~{README.md}

# L'adresse et le port servis
# Par les variables du déploiement : un changement du réseau ne fait pas une nouvelle version.
listen:
  url: ${SYNCYTIUM_URL}
  port: ${SYNCYTIUM_PORT}

# La base de l'application
# Le connecteur storage qui porte le modèle et ses données ; les autres storages de l'environnement servent la reprise.
storage: entrepot

# La journalisation
logging: ~{logging.yml}

# Le nettoyage des fichiers
cleanup: ~{cleanup.yml}

# Les connecteurs de l'environnement
connectors: ~{connectors.yml}
```

### Les clés d'un environnement

Voici, clé par clé, ce que le fichier d'un environnement peut porter :

- **`description:`** : le texte de l'environnement, en ligne ou par
  fichier ; dans l'entrepôt, `~{README.md}` porte aussi le texte du
  réseau que le D.A.T. reprend (D1427, D1433).
- **`listen:`** : l'adresse et le port servis, `url:` et `port:`, par des
  variables du déploiement (D1427, acquise D1435). `proxy:` y déclare le
  reverse proxy : `embedded` par défaut, Syncytium installe le sien et le
  démarre ; `external`, un autre l'assure (D2171, D2174). L'adresse
  relève en
  effet du déploiement, que Syncytium ne porte pas : une configuration
  réseau qui change ne doit pas demander une nouvelle version. Les
  valeurs sont dans le fichier des
  variables, `.env` par habitude (D1428) ; `syncytium init` le crée,
  toutes les variables référencées, nommées exactement, à renseigner,
  sans gabarit (D1429) ; le D.A.T. en expose la liste. Une variable
  est décrite dans la configuration, ou proposée par le contrat d'un
  connecteur (D2005).
- **`storage:`** : le nom du connecteur qui porte le modèle (D1094).
  Sans bloc `connectors:`, `storage: sqlite` désigne le connecteur
  implicite du mono-poste (D1114).
- **`retention:`** : la durée pendant laquelle la version antérieure
  est conservée après la bascule d'une migration de version, pour
  permettre d'y revenir (D2136, D2137). Par défaut, sept jours. Voir
  [la rétention de la version antérieure](../09-moteur/03-migration.md#la-rétention-de-la-version-antérieure).
- **`low_traffic:`** : la faible affluence, que le moteur attend avant
  de jouer une migration de version (D2163, D2164, D2169, D2177,
  D2178). Elle a trois propriétés :
  - `delay:` : le laps de temps, la durée du créneau le moins fréquenté
    de la journée, où la migration se déclenche ;
  - `connections:` : le nombre de connexions simultanées au plus ;
  - `window:` : la plage de dates glissantes, les derniers jours
    d'historique que le moteur regarde. Par défaut, `1w`, une semaine
    (D2179).

  Sans `delay:` ni `connections:`, le moteur les calcule d'après cet
  historique ; ils se déclarent quand l'historique ne suffit pas. Voir
  [le moment](../09-moteur/03-migration.md#le-moment--une-période-de-faible-affluence).
- **`data:`** : le dossier des fichiers téléchargés et dédiés à
  l'application, les binaires qui ne vont pas en base (D161, D2174,
  D2175). Il
  se nomme par une variable du déploiement,
  `${SYNCYTIUM_DATA_DIRECTORY}`. Par défaut, `data/`, à la racine du
  projet.
- **`volume:`** : le dossier interne, celui des fichiers qui
  appartiennent à l'application : ce que le moteur génère pour une
  version, le détail des anomalies d'une reprise (D2154, D2164, D2174,
  D2175).
  Il se nomme par une variable du déploiement,
  `${SYNCYTIUM_VOLUME_DIRECTORY}`. Par défaut, `volume/`, à la racine du
  projet. Les deux dossiers sont ignorés du git. Voir
  [le dossier interne](../09-moteur/02-ingestion.md#le-dossier-interne).
- **`mirror:`** : la base miroir, où les migrations se construisent
  avant de reporter leurs différences (D1044, D1890, D1891). Elle a
  deux propriétés (D1892) :
  - `storage:` : le connecteur de la base miroir. Par défaut,
    `memory`, un connecteur en mémoire ; il se configure pour une base
    très volumineuse (D1889) ;
  - `retention:` : la durée pendant laquelle le détail des passages se
    garde, dans les fichiers du dossier interne (D2164). Par défaut,
    quatre-vingt-dix jours ; le nettoyage se fait à chaque début de
    journée (D1894).

  La clé s'écrit en forme courte ou en bloc (D1894) :
  - `mirror: temporaire` : le connecteur seul, la rétention par
    défaut ;
  - `mirror: temporaire[5d]` : le connecteur, et la rétention entre
    crochets ;
  - `mirror: { storage: temporaire, retention: 5d }` : le bloc, qui
    détaille le connecteur et la durée.
- **`logging:`** : la journalisation, `~{logging.yml}` (D343, D830). Le
  fichier porte ses clés à la racine, la clé `logging:` nomme déjà la
  section (D1092) : `level:` (`verbose`, `debug`, `info`, `warning`,
  `error`, `exception`), `output:` le fichier daté au nom du projet,
  `max_size:` et `backups:` les dimensions. Le staging est bavard, la
  production en `info`, le passif en `warning`. La rétention est une
  règle de `cleanup.yml`.
- **`cleanup:`** : le nettoyage, `~{cleanup.yml}` (D1073–D1075). Le
  fichier porte à sa racine des règles de rétention nommées,
  comme `journal:`. Chacune supprime, dans un dossier
  (`directory:`), les fichiers d'un `pattern:` qui dépassent la
  `retention:`, tous les `interval:`. La rétention est une durée, `90d`,
  ou un nombre sans unité, les n derniers fichiers (D1076). Le journal
  et les watchers y ont leur règle (D1070, D1071) ; le détail d'une
  migration n'en relève pas : il vit dans les fichiers du dossier
  interne, et `retention:`, sous `mirror:`, le règle (D2164).
- **`connectors:`** : les connecteurs de l'environnement,
  `~{connectors.yml}`, chacun par son rôle nommé (D617) : `type:` la
  famille, `class:` l'implémentation, `parameters:` avec les secrets
  marqués `*`. Le détail dans [les connecteurs](../05-connecteurs/README.md).
- **`settings:`** : facultatif, les réglages techniques propres à
  l'environnement, valables pour toutes ses versions (D342, D1095).
  Aucun des cinq cas ne l'écrit.
- **`documentation:`** : facultatif, la personnalisation de la
  génération pour cet environnement, `output:` où vont les fichiers,
  `notify:` ce qui se notifie et à qui, `publish:` ce qui se publie
  (D1167). C'est l'un des quatre lieux de `documentation.yml` (D1164) :
  la version porte `templates:`, `pages:`, `scenarios:` (D1219), le
  module `glossary:` et `regulation:`, le projet ses clés directement
  dans `syncytium.yml`. Rien n'est obligatoire : sans ces fichiers,
  Syncytium génère tout avec ses défauts (D1090). Le détail dans
  [documentation.md](../../documentation.md) §12.
- **`replication:`** : dans `passive.yml` seulement, le lien actif/passif
  du PCA-PRA (D114, D724–D726). La forme courte, `replication: disabled`,
  est le défaut (D725). La forme riche porte `mode:`, `brut`,
  `differential` (D1534) ou `synchronous`, et `every:`, le rythme ;
  `synchronous` sans `every:` est le flux continu. Actif et passif sont
  aux mêmes versions et configurations (D744). Le détail dans
  [l'instance passive](../10-administration/06-environnements.md#linstance-passive).
- **`dataset:`** : dans la sandbox de démonstration, le jeu de données
  (D1503–D1505). Cette sandbox a tous ses connecteurs mockés et son
  storage remplacé par un sqlite (D1503) ou par un storage de classe
  `memory` (D1045, D1507–D1508). La clé est une carte, chaque entité vers
  son fichier CSV, dans le gabarit de l'import (D1211, D1412, D1537) ;
  l'ordre de la carte est l'ordre de chargement, les référentiels
  d'abord. Les fichiers sont chargés par le dry-run tout-ou-rien (D234)
  à l'initialisation et à la recharge (D922). Les données peuvent être
  inventées, réelles ou générées par l'IA : elles sont de la
  responsabilité du concepteur et des outils qu'il utilise (D1504).
- **`security_advisories:`** : la veille des CVE (D1431, D1444). `url:`
  est l'adresse du fichier d'avis de sécurité publié par le projet pour
  le core, par une variable du déploiement ; `every:` le rythme de
  lecture. Le bloc absent, la veille n'est pas reliée ; présent,
  l'administrateur l'a autorisée.

```yaml
# Le jeu de données de la sandbox de démonstration
# Une carte, chaque entité vers son fichier CSV ; l'ordre de la carte est l'ordre de chargement, les référentiels
# d'abord.
dataset:
  technique.article: ~{demo/articles.csv}
  stock.depot: ~{demo/depots.csv}
```

```yaml
# La veille des avis de sécurité
# L'adresse du fichier d'avis publié pour le core, par une variable du déploiement, et le rythme de lecture.
security_advisories:
  url: ${SYNCYTIUM_ADVISORIES_URL}
  every: 1d
```

## 3.3 `versions/` — le cycle de vie en dossiers

Le statut d'une version est son emplacement (D338, D340). Déposer une
version dans un dossier, c'est la publier pour l'environnement de ce
dossier. Il y a cinq dossiers possibles (D2238) :

- `beta/`, sur le staging ;
- `preproduction/`, sur la préproduction : la version en passe d'être
  homologuée ;
- `production/`, sur la production ;
- `deprecated/`, les versions dépréciées, conservées ;
- `forbidden/`, les versions interdites, conservées. Une version que
  l'on quitte par une restauration y est déplacée : sans ce geste, le
  moteur y retournerait (D2194).

Il n'y a pas de dossier `sandbox/` (D2165, D2167). Une version `beta`
ou `preproduction` fonctionne dans une sandbox, l'environnement que son
statut désigne :
voir [la sandbox](../09-moteur/02-ingestion.md#la-sandbox).

Dans `deprecated/`, la dépréciation est effective : la version est
dépréciée pour de bon, par le dépôt de son dossier et par son statut
déclaré dans `versions.yml` (D1869). Le bloc `deprecation:` est autre
chose : il s'écrit sur un élément d'une version en service, un champ,
une entité, une surface, une opération, et annonce seulement son
retrait (D1871).

Seuls les statuts utilisés se déclarent dans `versions.yml` (D804).
Aucun n'est obligatoire : `production` peut se déclarer sans `beta`
(D1115), et un projet sans préproduction ne déclare pas
`preproduction` (D2237, D2238). Le statut porte son environnement, et
liste ses versions par un
pattern (D805, D806).

```yaml
# Le statut beta
beta: ~{beta/beta.yml}

# Le statut production
production: ~{production/production.yml}
```

```yaml
# L'environnement qui sert les versions de ce statut
environment: staging

# Les versions du statut : tous les dossiers qui portent un numéro en quatre nombres
versions:
  - ~{v[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+/version\.yml}
```

Les transitions sont des gestes de fichier, dans un seul sens (D344,
D345) :

- `beta` vers `preproduction`, quand la version est prête à être
  homologuée (D2238) ;
- `preproduction` vers `production` ;
- `beta` vers `production`, sans passer par la préproduction ;
- `production` vers `deprecated` ou `forbidden` ;
- `beta` ou `preproduction` vers `forbidden` ;
- jamais l'inverse ; une même version dans deux dossiers est une erreur.

Les statuts et leurs transitions, dans un seul sens (D344, D345) :

```mermaid
stateDiagram-v2
    direction LR
    [*] --> beta : la version déposée
    beta --> preproduction : avant l'homologation, from conservé
    preproduction --> production : la promotion, from retiré
    preproduction --> forbidden : l'interdiction
    beta --> production : la promotion, from retiré
    beta --> forbidden : l'interdiction
    production --> deprecated : la dépréciation
    production --> forbidden : l'interdiction
    deprecated --> [*] : conservée
    forbidden --> [*] : conservée
```

Une version a quatre nombres croissants, `<majeure>.<mineure>.<indice>.<build>`
(D324). Le moteur tient le registre des versions essayées (D326) : une
version en erreur n'est pas réessayée sans incrément du build. Un format
déclaré plus récent que le moteur est refusé (D330).

## 3.4 `version.yml` — l'entrée de la version

Le fichier d'une version nomme ce qu'elle contient : ses langues, ses
notes, ses réglages, ses groupes, ses migrations, ses modules, ses hooks,
ses ressources ; et, au besoin, les droits d'action de toute
l'application, `allow:`, l'étage le plus loin de la cascade (D1796), au
chapitre 7.

```yaml
# Le numéro de la version
version: 1.0.0.0

# Les langues de la version, la première par défaut
languages: fr

# Les notes de version
# Les évolutions de cette version ; l'historique se lit par la concaténation des notes.
release_notes: |
  La première version de l'entrepôt de données.

# Les auteurs de la version
authors: Aymeric Lesert

# La documentation de la version : les pages, les scénarios, les gabarits
documentation: ~{documentation.yml}

# Les réglages de la version : la maison des types et des paramètres
settings: ~{settings.yml}

# Les groupes
groups: ~{groups.yml}

# Les migrations déclarées
migrations: ~{migration/migration.yml}

# Les modules, en liste explicite
modules:
  - ~{technique/technique.yml}
  - ~{tiers/tiers.yml}

# Les hooks de la version
hooks: ~{hooks/hooks.yml}

# Les ressources versionnables, chacune avec son crédit
resources: ~{resources/resources.yml}
```

Sous `beta` seulement, deux clés de plus (D2166, D2168). `from:` nomme
la version d'origine, par son seul numéro, `from: v1.0.0.1` : sa base
est copiée dans la sandbox. Sans `from:`, l'origine est la dernière
version en production (D2177). `migrate:` dit si cette copie est migrée :
`true` par défaut, `false` pour la copie seule (D2171). À la promotion,
le concepteur retire `from:` en déplaçant le dossier (D928) : voir
[la sandbox](../09-moteur/02-ingestion.md#la-sandbox). Les décisions des
autres clés : D217 et D1101 pour les
langues, D808 et D1096 pour les notes, D1355 pour les auteurs, D1219
pour la documentation, D662 pour les migrations, D415 et D766 pour la
liste des modules, D777 pour les hooks, D803, D1384 et D1529 pour les
ressources.

### Les langues de la version

`languages:` liste les langues que la version gère, de une à trois ; la
première est la langue par défaut (D217, D219, D1101). Ajouter ou
retirer une langue fait une nouvelle version.

- **Une seule langue** : `label:`, `hint:` et `description:` s'écrivent
  en texte simple, `description: Le prix d'achat.` ; la forme par langue
  reste admise.
- **Plusieurs langues** : chaque texte précise ses langues,
  `label: { fr: Prix, en: Price }`. Un texte simple est une erreur
  d'ingestion. Une langue de la liste absente d'un texte est une erreur
  d'ingestion (D1474) : la règle vaut pour les libellés, les aides, les
  descriptions, les md, les gabarits PDF et mails, la skill, le
  glossaire des termes (D1475), les descriptions de la reprise (D1517).
- Une langue d'un texte qui n'est plus dans la liste n'est pas une
  erreur : la langue par défaut est employée (D1101).

L'entrepôt parle le français seul ; la banque parle le français,
l'anglais et l'espagnol.

### Une langue que le core ne porte pas

Le projet peut apporter une langue (D1465). La commande
`syncytium language fr pt` construit le catalogue à traduire : tous les
items du core, codifiés (D1160), avec leurs textes de référence en `fr`,
et lui seul (D1466). Le concepteur le traduit item par item.

- **La langue n'est pas un hook** (D1671) : c'est un composant de
  langue porté par le socle. Le projet en apporte une par son code,
  dans `languages:` ; tout ce qui porte du texte en dépend. Son
  catalogue et ce qui est propre à la langue, le fuseau, les formats,
  le sens d'écriture (D217, D1471), vivent dans `languages/pt/` à la
  racine de la version, en proposition.
- **Il doit être complet** : un item manquant est une erreur d'ingestion
  (D1468) ; la même règle que pour les textes du projet (D1474). Un hook
  du core sans cette langue est complété par l'application dans sa
  couche (D1163).
- **Les textes du projet suivent** : `pt` entre dans `languages:`, et
  chaque `label:`, `hint:`, `description:` la porte comme toute langue
  de la version.
- **Cette langue peut devenir la langue technique** de l'instance
  (D1460) : la commande construit aussi les erreurs, les journaux et les
  traces du core.
- La référence du développeur (D1411) et la skill du core (D1410)
  restent au core, lues dans sa langue par défaut. Un catalogue complet
  est prêt à entrer dans le core ; quand un core le porte, le fichier du
  projet devient une surcharge (D1163).
