# Le fonctionnement du moteur

> **Le moteur** est le programme de Syncytium. Il lit la description
> d'une application, la convertit dans sa logique interne, puis sert
> l'application : ses écrans, ses API, ses opérations
> ([glossaire](../../glossaire.md)).

Les huit premiers chapitres disent ce que le concepteur écrit. Celui-ci
passe de l'autre côté : il dit ce que le moteur fait de cette écriture.
Il commence par le moment où presque tout se joue, le démarrage d'une
version, avec son ingestion et la migration de ses données (D1784). Il
suit ensuite une reprise, la migration des données d'un autre système,
pendant qu'elle s'exécute, puis ce qu'elle laisse derrière elle (D1880,
D1881). Il finit par ce qui tient
l'application debout : le démarrage de l'instance, son arrêt et ses
secours, les secrets et le chiffrement, la disponibilité. Ce premier
fichier pose l'image d'ensemble, les cinq temps du moteur, et un
principe qui les traverse tous : le traitement en masse. L'entrepôt (le
cas 5) reste le fil rouge des exemples. Les décisions citées entre
parenthèses renvoient au [registre](../../conception.md).

## Le sommaire

1. Le fonctionnement du moteur
   - [La description et le moteur](#la-description-et-le-moteur)
   - [Les cinq temps du moteur](#les-cinq-temps-du-moteur)
   - [Le traitement en masse](#le-traitement-en-masse)
   - [Ce qui quitte le chapitre](#ce-qui-quitte-le-chapitre)
   - [Les décisions](#les-décisions)
2. [Le démarrage d'une version](02-ingestion.md)
   - [Le chemin d'une version](02-ingestion.md#le-chemin-dune-version)
   - [Les contrôles](02-ingestion.md#les-contrôles)
   - [L'identité d'une version](02-ingestion.md#lidentité-dune-version)
   - [Le registre des versions](02-ingestion.md#le-registre-des-versions)
   - [L'estampille](02-ingestion.md#lestampille)
   - [Après l'ingestion](02-ingestion.md#après-lingestion)
   - [La sandbox](02-ingestion.md#la-sandbox)
3. [La migration de version : le mécanisme](03-migration.md)
   - [Ce qui déclenche le mécanisme](03-migration.md#ce-qui-déclenche-le-mécanisme)
   - [La comparaison des facettes](03-migration.md#la-comparaison-des-facettes)
   - [Les deux facettes sont identiques](03-migration.md#les-deux-facettes-sont-identiques)
   - [Les deux facettes diffèrent](03-migration.md#les-deux-facettes-diffèrent)
   - [L'issue](03-migration.md#lissue)
   - [Pendant la migration](03-migration.md#pendant-la-migration)
   - [La bascule](03-migration.md#la-bascule)
   - [Le retour en arrière](03-migration.md#le-retour-en-arrière)
   - [Le changement de connecteur](03-migration.md#le-changement-de-connecteur)
   - [Ce que le mécanisme coûte](03-migration.md#ce-que-le-mécanisme-coûte)
4. [L'exécution d'un passage](04-passage.md)
   - [Le déroulé](04-passage.md#le-déroulé)
   - [La lecture de la source](04-passage.md#la-lecture-de-la-source)
   - [Les cinq phases, en marche](04-passage.md#les-cinq-phases-en-marche)
   - [La base miroir et la transaction](04-passage.md#la-base-miroir-et-la-transaction)
   - [Le contrôle d'intégrité](04-passage.md#le-contrôle-dintégrité)
   - [La comparaison et la bascule](04-passage.md#la-comparaison-et-la-bascule)
   - [Le cache](04-passage.md#le-cache)
   - [Un passage à la fois](04-passage.md#un-passage-à-la-fois)
   - [Le double fonctionnement, une alternative](04-passage.md#le-double-fonctionnement-une-alternative)
5. [Ce qu'un passage laisse](05-suivi.md)
   - [La table des clés d'origine](05-suivi.md#la-table-des-clés-dorigine)
   - [Le modèle lu et ses versions](05-suivi.md#le-modèle-lu-et-ses-versions)
   - [La ligne d'exécution](05-suivi.md#la-ligne-dexécution)
   - [Les compteurs](05-suivi.md#les-compteurs)
   - [Les indicateurs](05-suivi.md#les-indicateurs)
   - [Les anomalies](05-suivi.md#les-anomalies)
   - [Le détail et sa rétention](05-suivi.md#le-détail-et-sa-rétention)
   - [Les rapports](05-suivi.md#les-rapports)
6. [Le démarrage de l'instance et le secours](06-demarrage.md)
   - [Les vérifications du démarrage](06-demarrage.md#les-vérifications-du-démarrage)
   - [L'arrêt de l'application](06-demarrage.md#larrêt-de-lapplication)
   - [Le compte de secours](06-demarrage.md#le-compte-de-secours)
   - [Les trois secours](06-demarrage.md#les-trois-secours)
7. [Les secrets et le chiffrement](07-secrets.md)
   - [Le patron unique des secrets](07-secrets.md#le-patron-unique-des-secrets)
   - [La rotation des clés](07-secrets.md#la-rotation-des-clés)
   - [Le chiffrement en transit](07-secrets.md#le-chiffrement-en-transit)
   - [Ce que le moteur sert au navigateur](07-secrets.md#ce-que-le-moteur-sert-au-navigateur)
   - [Le chiffrement au repos](07-secrets.md#le-chiffrement-au-repos)
8. [La disponibilité](08-disponibilite.md)
   - [Les fusibles](08-disponibilite.md#les-fusibles)
   - [La position de sécurité](08-disponibilite.md#la-position-de-sécurité)
   - [Les frontières d'extension](08-disponibilite.md#les-frontières-dextension)
   - [La continuité pendant une migration](08-disponibilite.md#la-continuité-pendant-une-migration)

## La description et le moteur

Le concepteur écrit des fichiers. Le moteur ne s'exécute pas sur ces
fichiers : il les ingère, c'est-à-dire qu'il les convertit une fois
pour toutes dans sa logique interne, la forme compilée qu'il exécute
(D327). Pour qui a déjà écrit un
programme, l'image la plus proche est celle d'un compilateur :
l'ingestion est une compilation à chaud de l'application (D2134).

| Avec un compilateur | Avec Syncytium |
|---|---|
| le langage, et le compilateur qui le connaît | `from:`, en tête de `syncytium.yml` : le cadre, et le compilateur utilisé |
| le code source | la configuration |
| la compilation, qui refuse un programme incorrect avant qu'il s'exécute | l'ingestion, qui refuse une version incorrecte avant qu'elle serve |
| le programme compilé | la logique interne |
| le programme qui s'exécute | l'application servie |

```mermaid
%%{init: {"flowchart": {"curve": "stepAfter"}}}%%
flowchart LR
    subgraph E["ce que le concepteur écrit"]
        F["from: Syncytium-1.0<br/>le cadre et le compilateur"]
        C["la configuration<br/>le code source"]
    end
    subgraph M["le moteur"]
        I["l'ingestion<br/>la compilation à chaud"]
        L["la logique interne<br/>le programme compilé"]
    end
    A["l'application servie<br/>les écrans, les API, les opérations"]
    F --> I
    C --> I
    I --> L
    L --> A
```

L'ingestion est ainsi l'enveloppe de l'application : rien n'est servi
qui ne l'ait traversée, et c'est elle qui en garantit le bon
fonctionnement. La comparaison s'arrête en un point. Un compilateur ne
touche pas aux données ; l'ingestion, elle, migre aussi les données qui
existent, et sans arrêter l'application : c'est ce que dit « à chaud ».

Il y a donc deux régimes : à l'ingestion, puis après elle (D1784) :

| | À l'ingestion | Après l'ingestion |
|---|---|---|
| les fichiers | ils sont lus, et vérifiés en entier | ils sont gardés pour trace |
| les contrôles | ceux de la description, nombreux | ceux des données, à chaque écriture : les droits, l'intégrité |
| ce qui sert l'application | rien encore | la logique interne |

Une erreur dans la description de l'application ne peut donc apparaître
qu'à un seul moment, le démarrage d'une version. C'est ce qui fait de l'ingestion le cœur de
ce chapitre.

## Les cinq temps du moteur

| Le temps | Ce que fait le moteur | Où le lire |
|---|---|---|
| une version démarre | il l'ingère : il la contrôle dès le dépôt, la convertit, migre les données quand l'affluence est faible, puis l'active | [le démarrage d'une version](02-ingestion.md), [la migration de version](03-migration.md) |
| une reprise s'exécute | un passage lit la source, contrôle, compare, puis reporte les différences ; il garde de quoi suivre la qualité | [l'exécution d'un passage](04-passage.md), [ce qu'un passage laisse](05-suivi.md) |
| l'instance démarre | il vérifie qu'il peut servir sans risque, et offre un secours quand l'entrée est impossible | [le démarrage de l'instance](06-demarrage.md) |
| l'application tourne | il protège les secrets, chiffre les échanges, et borne ce qui s'exécute | [les secrets et le chiffrement](07-secrets.md), [la disponibilité](08-disponibilite.md) |
| l'application s'arrête | il la met en position de sécurité, pour assurer un bon redémarrage ; même après un arrêt brutal, il garde une position de repli | [l'arrêt de l'application](06-demarrage.md#larrêt-de-lapplication) |

Les deux premiers temps se lisent sur un seul schéma. La description
passe par l'ingestion ; une source passe par un passage ; tous deux
aboutissent à la base, que l'application sert.

```mermaid
%%{init: {"flowchart": {"curve": "stepAfter"}}}%%
flowchart LR
    D["la description<br/>le dossier d'une version"]
    I["l'ingestion"]
    L["la logique interne"]
    A["l'application servie<br/>les écrans, les API"]
    B["la base<br/>et son estampille"]
    S["une source"]
    P["un passage"]
    D --> I
    I -- "la conversion" --> L
    I -- "la migration de version" --> B
    L --> A
    A -- "lit et écrit" --> B
    S --> P
    P -- "les différences" --> B
```

## Le traitement en masse

> **Le traitement en masse** lit et écrit les données par lots, plutôt
> que ligne à ligne ([glossaire](../../glossaire.md)).

Le moteur manipule souvent beaucoup de lignes d'un coup : une reprise,
une rotation des clés, une écriture par l'API. Traitées une à une, ces
lignes demandent chacune un échange avec la base, et le traitement
risque de prendre beaucoup de temps. Le moteur privilégie donc partout
le traitement en masse : lire et écrire par lot réduit de façon
drastique les temps d'exécution (D2158).

Le principe se retrouve d'un bout à l'autre du moteur :

| Où | Comment | Où le lire |
|---|---|---|
| le contrat du storage | l'écriture porte une liste d'enregistrements, que la classe traite par son mécanisme de masse ; la lecture rend un curseur, qui avance au fil du parcours (D688, D689) | [le contrat](../05-connecteurs/05-storage.md#le-contrat) |
| un passage de reprise | la source est lue par lots ; les différences sont reportées en une transaction (D1041) | [l'exécution d'un passage](04-passage.md) |
| la rotation des clés | elle rechiffre en masse, en une transaction (D730) | [la rotation des clés](07-secrets.md#la-rotation-des-clés) |
| les API | une écriture se fait par lot ; la taille du lot est l'affaire de Syncytium, non de l'appelant (D101, D1437) | le chapitre 13 |

Dans l'entrepôt (le cas 5), le passage de la nuit ne lit pas les lignes
de la source une à une : il les lit par lots, et reporte ses
différences dans l'entrepôt en une seule transaction.

### La taille du lot

Un lot a une taille : le nombre de lignes lues ou écrites en une fois.
Cette taille se paramètre (D2159), par la clé `lot_size:` (D2172). Trois
valeurs la décrivent :

| `lot_size:` | Ce qu'elle veut dire |
|---|---|
| `1` | le traitement unitaire : une ligne à la fois |
| `-1`, la valeur par défaut | tout en une seule fois : un seul lot, quel que soit le nombre de lignes (D2173) |
| un nombre `n` | des lots de `n` lignes |

```yaml
# La taille du lot
# Le nombre de lignes lues ou écrites en une fois ; 1, ligne à ligne ; -1, tout en une seule fois, le défaut.
lot_size: 2000
```

Les deux extrêmes ont chacun leur limite. Ligne à ligne, le traitement
multiplie les échanges avec la base. Tout en une fois, il cesse d'être
économe sur de très gros volumes : un lot de plusieurs millions de
lignes pèse d'un bloc sur la mémoire et sur la base. Entre les deux, il
existe une taille exploitable, et c'est elle qu'il faut pouvoir régler.

Supposons une entité de trois millions de lignes :

| `lot_size:` | Le nombre de lots |
|---|---|
| `1` | trois millions, d'une ligne chacun |
| `10000` | trois cents, de dix mille lignes chacun |
| `-1` | un seul, de trois millions de lignes |

Le concepteur n'écrit donc la clé que là où le volume le demande. Une
entité qui ne la déclare pas se traite tout en une seule fois : sur
quelques milliers de lignes, c'est le plus simple, et le plus rapide.

La taille du lot règle le nombre de lignes par échange avec la base.
Elle ne change pas la transaction : un passage reporte toujours ses
différences en une transaction, en un ou plusieurs lots (D1041, D2162).
Ces lots d'écriture suivent la `lot_size:` de l'entité du modèle qui les
reçoit, non celle de l'entité source (D2193).

### Une taille par entité

Toutes les entités ne se valent pas : une ligne de quelques champs pèse
peu, une ligne de plus de cent champs pèse lourd. `lot_size:` s'écrit
donc à l'entête d'une entité (D2160), à l'un de ces deux endroits :

| Où elle se déclare | Ce qu'elle règle | Où le lire |
|---|---|---|
| à une entité de la source | la lecture de cette table, pendant un passage | [la description d'une entité source](../08-migration/03-sources.md#la-description-dune-entité-source) |
| à une entité du modèle | le traitement en masse de cette entité, dans l'application ; l'écriture des différences d'un passage en fait partie (D2193) | [l'entité](../02-modele/02-entite.md) |

Ce qui guide le choix de la taille :

| L'entité | La taille du lot |
|---|---|
| peu de champs | une taille importante |
| un très grand nombre de champs, ou des champs complexes | une taille plus modeste |

Dans l'entrepôt (le cas 5), les tables de PMI, le système d'origine,
n'ont pas la même largeur. La table `TARIF` a 15 colonnes : elle supporte de grands lots.
La table `ARTICLE` en a 181 : elle demande des lots plus modestes.

## Ce qui quitte le chapitre

Le chapitre dit ce que le moteur fait ; ce que l'on fait du moteur est
ailleurs :

- **vers le chapitre 10, l'administration et l'exploitation** :
  - le détail du module `_migration`, ses entités, ses surfaces, sa
    facette documentation (D2010) ;
  - le cadre commun des commandes de `syncytium` (D2098) ;
  - la sauvegarde, la restauration, les environnements, l'instance
    passive (D1785) ;
  - la vie de l'instance d'une sandbox (D912) ;
  - le quotidien des comptes, les journaux et leur rétention (D1786) ;
  - la supervision des tâches (D1689) ;
- **vers le chapitre 11, la télémétrie** : la détection après coup des
  usages anormaux (D43, D1786) ;
- **vers le chapitre 13, les API** : la compatibilité vue de l'API, les
  versions servies, la limite des appels du côté du technicien, le
  volet d'une règle d'`exchange/` qui sert une API d'une autre version
  (D1996), et l'abonnement d'une application à un type d'événement, ses
  routes et la liste des types (D2171).

Deux sujets voisins sont déjà écrits : ce que le concepteur écrit pour
une migration, au [chapitre 8](../08-migration/README.md) ; l'intégrité
des données en fonctionnement, au
[chapitre 7](../07-securite/README.md).

Ce qui attend le chapitre 10 reste dans
[administration.md](../../administration.md) et dans
[migration.md](../../migration.md).

## Les décisions

Ce chapitre repose sur les décisions de la famille « le fonctionnement du
moteur », constituée à son ouverture, le 23/11/2026 (D2129). Il vient de deux
artefacts préparatoires : `administration.md`, pour ce que les chapitres 7 et 8
y avaient envoyé (D1824, D2033), et `migration.md`, pour l'exécution d'un
passage (D1028) ; tous deux restent en place jusqu'au chapitre 10 (D2010).
La famille compte 144 décisions au registre :
D7–D10, D33, D81, D93, D326–D332, D344, D631, D672, D674–D679, D705–D708, D718, D730, D745, D801, D861–D862, D901–D902, D915–D916, D918–D922, D927–D928, D933, D944, D1032–D1034, D1036–D1037, D1040–D1041, D1043, D1046–D1057, D1059–D1060, D1065, D1068, D1077, D1079–D1080, D1920, D1928, D1952, D1954–D1955, D1974–D1975, D1977–D1979, D1994, D2134–D2149, D2151–D2188, D2190–D2194, D2196.
