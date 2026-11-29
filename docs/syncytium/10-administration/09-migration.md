# Le module `_migration`

> **Le module `_migration`** est le module interne qui pilote et
> supervise la reprise des données : il garde ce que chaque passage
> laisse, et le montre à l'administrateur
> ([glossaire](../../glossaire.md)).

Une reprise de données ne se juge pas en une nuit. Elle tourne des
semaines, parfois des années, à côté du système d'origine : chaque
passage relit, contrôle, refuse, reporte. Il faut pouvoir répondre, le
matin, à des questions simples : la nuit s'est-elle bien passée,
qu'est-ce qui a été refusé, la qualité progresse-t-elle. Le chapitre 8
dit comment une migration se décrit ; le chapitre 9, comment un
passage s'exécute et ce qu'il laisse. Celui-ci décrit l'outil qui rend
tout cela visible : un module que Syncytium porte lui-même. Le fichier
en donne le principe, le modèle, entité par entité, puis les surfaces,
les opérations, et ce que devient une ligne refusée d'un passage à
l'autre. Les noms des entités et des champs y sont en proposition
(D1021). Les décisions citées entre parenthèses renvoient au
[registre](../../conception.md).

## Le sommaire

- [Le principe](#le-principe)
  - [Un module du socle](#un-module-du-socle)
  - [Trois lecteurs](#trois-lecteurs)
- [Le modèle](#le-modèle)
  - [Les neuf entités](#les-neuf-entités)
  - [`migration`, le processus déclaré](#migration-le-processus-déclaré)
  - [`passage`, la ligne d'exécution](#passage-la-ligne-dexécution)
  - [`passage_source`, les compteurs de l'origine](#passage_source-les-compteurs-de-lorigine)
  - [`passage_cible` et `passage_regle`](#passage_cible-et-passage_regle)
  - [`cle`, la table des clés d'origine](#cle-la-table-des-clés-dorigine)
  - [`modele` et `anomalie_modele`](#modele-et-anomalie_modele)
  - [`anomalie`, dans le fichier de détail](#anomalie-dans-le-fichier-de-détail)
- [Les surfaces](#les-surfaces)
- [Les opérations](#les-opérations)
  - [`migrate` et `reset_coverage`](#migrate-et-reset_coverage)
  - [Lancer, interrompre, relancer](#lancer-interrompre-relancer)
  - [La copie et la recharge](#la-copie-et-la-recharge)
- [Une ligne refusée, d'un passage à l'autre](#une-ligne-refusée-dun-passage-à-lautre)

## Le principe

### Un module du socle

Quatre règles situent le module :

- **il est présent dans Syncytium** : ce n'est pas aux applications de
  l'exposer (D1028). Aucune configuration ne le déclare ; il s'active
  dès qu'une version déclare `migrations:`, et son entrée paraît alors
  au menu d'administration (D711) ;
- **son nom porte le préfixe `_`** des modules internes (D1029). Ses
  adresses s'écrivent `_migration.passage`, pour une entité, et
  `_migration[suivi]`, pour un tableau de bord ;
- **il est en lecture seule par construction** (D1030) : le moteur
  seul l'alimente, les administrateurs le consultent. Aucun droit
  d'action n'a besoin de le fermer ;
- **il vaut pour toute migration** (D1031) : quels que soient le
  système d'origine, le connecteur, le nombre de sources et de règles.

### Trois lecteurs

Le module garde de chaque passage ce que trois lecteurs attendent :

| Qui | Sa question | Ce qui y répond |
|---|---|---|
| le concepteur | où en est l'analyse du système d'origine ? qu'est-ce qui cloche dans sa description ? | le modèle lu et ses versions, la complétude du schéma, les anomalies du modèle |
| les métiers, les destinataires que les rapports nomment | qu'est-ce qui a été refusé, pourquoi, et comment le corriger à l'origine ? | les anomalies des enregistrements, réunies par destinataire |
| l'administrateur | le passage s'est-il bien déroulé ? la qualité progresse-t-elle ? | la ligne d'exécution : l'état, les horodatages, les compteurs, les indicateurs dans le temps |

Le partage avec les chapitres voisins tient en trois lignes :

| Le sujet | Où le lire |
|---|---|
| ce que le concepteur écrit : les sources, les règles, les rapports | [la migration](../08-migration/README.md) |
| ce que le moteur fait pendant un passage | [l'exécution d'un passage](../09-moteur/04-passage.md) |
| ce que les compteurs, les indicateurs et les anomalies veulent dire | [ce qu'un passage laisse](../09-moteur/05-suivi.md) |

## Le modèle

### Les neuf entités

Le module est fait de neuf entités. Huit vivent en base ; la
neuvième, le détail des anomalies, vit dans des fichiers (D2164).

```mermaid
%%{init: {"flowchart": {"curve": "stepAfter"}}}%%
flowchart LR
    M["migration<br/>le processus déclaré"]
    P["passage<br/>la ligne d'exécution"]
    PS["passage_source<br/>par entité source"]
    PC["passage_cible<br/>par entité de destination"]
    PR["passage_regle<br/>par règle"]
    AM["anomalie_modele<br/>les anomalies du modèle"]
    C["cle<br/>la table des clés d'origine"]
    MO["modele<br/>les versions du modèle lu"]
    A["anomalie<br/>dans le fichier de détail"]
    M --> P
    M --> C
    M --> MO
    P --> PS
    P --> PC
    P --> PR
    P --> AM
    P -. "son fichier" .-> A
```

| L'entité | Ce qu'elle porte | Combien de temps |
|---|---|---|
| `migration` | un processus de migration, tel que le moteur l'a lu | autant que la migration |
| `passage` | une exécution : son état, ses horodatages, ses indicateurs | sans limite (D1068) |
| `passage_source`, `passage_cible`, `passage_regle` | les trois jeux de compteurs d'un passage | sans limite |
| `anomalie_modele` | les anomalies du modèle de la source, pour un passage | sans limite |
| `cle` | la table des clés d'origine | autant que la migration |
| `modele` | les versions du modèle lu dans la source | autant que la migration |
| `anomalie` | une erreur d'un enregistrement | le temps de la rétention du détail, quatre-vingt-dix jours par défaut (D1892) |

Les entités gardées sans limite tracent la qualité dans le temps : des
indicateurs qui montent, au fil des ajustements du concepteur (D668).
Les tables qui suivent donnent les champs de chaque entité.

### `migration`, le processus déclaré

Un processus de migration est une entrée de `migration.yml` : `cegid`,
dans l'entrepôt (le cas 5). L'entité en garde ce que le moteur a lu
(D662) :

| Le champ | Son type | Ce qu'il porte |
|---|---|---|
| `nom` | un texte ; l'identité | la clé du processus dans `migration.yml` |
| `from` | un texte | le connecteur de la base d'origine |
| `mode` | un énuméré : `absolute`, `relative` | le mode du processus (D671) |
| `reset` | un booléen | les tables de destination sont-elles vidées avant l'import |
| `passages` | une liste de `passage` | un par exécution de `migrate` (D667) |
| `cles` | une liste de `cle` | la table des clés d'origine (D1047) |
| `modeles` | une liste de `modele` | les versions du modèle lu (D1053) |
| `dernier_passage` | calculé | le dernier de `passages` |

L'entité est historisée : un changement du mode ou de la base d'origine
se retrouve. La base miroir n'y figure pas : elle se déclare à
l'environnement, non au processus (D1890).

### `passage`, la ligne d'exécution

Chaque exécution de `migrate` est un passage. C'est un fait : il ne se
corrige pas, et l'entité n'est pas historisée.

| Le champ | Son type | Ce qu'il porte |
|---|---|---|
| `debut` | une date et une heure ; l'identité, au sein du processus | le début du passage |
| `fin` | une date et une heure | sa fin |
| `bascule` | une date et une heure | le moment où les différences sont reportées dans l'application (D1041) |
| `declencheur` | un énuméré : `planifie`, `manuel`, `api` | ce qui a lancé le passage |
| `etat` | un énuméré : `en_cours`, `reussi`, `en_erreur`, `refuse`, `interrompu` | les cinq états (D1079) |
| `cause` | un texte | l'erreur, le refus ou l'interruption |
| `version` | un texte | la version de la configuration exécutée |
| `fichier` | un texte | le fichier du détail des anomalies (D2171) |
| `sources`, `cibles`, `regles` | des listes | les trois jeux de compteurs |
| `anomalies_modele` | une liste | les anomalies du modèle |
| `completude_schema` | un pourcentage, calculé | les colonnes conformes, rapportées aux colonnes décrites (D1060) |
| `couverture_donnees` | un pourcentage, calculé | les lignes lues sans erreur, rapportées aux lignes lues (D1056) |
| `duree` | une durée, calculée | de `debut` à `fin` |

Les deux indicateurs se calculent sur les compteurs des entités
sources du passage. Leur sens est au chapitre 9 :
[les indicateurs](../09-moteur/05-suivi.md#les-indicateurs).

### `passage_source`, les compteurs de l'origine

Une ligne par entité source et par passage (D1048, D1055) :

| Le champ | Ce qu'il porte |
|---|---|
| `source` ; l'identité, au sein du passage | le nom de l'entité source |
| `debut`, `fin` | la vérification et la lecture, les phases 1 et 2 |
| `lisible` | faux si l'entité n'a pas pu être lue (D1053) |
| `colonnes_chargees` | l'instantané : les colonnes lues à ce passage (D1054) |
| `colonnes_decrites`, `colonnes_conformes` | la matière de la complétude du schéma (D1060) |
| `total`, `filtrees`, `hors_plage`, `lues` | le total de la table et sa répartition |
| `nouvelles`, `modifiees`, `non_modifiees`, `supprimees` | parmi les lignes lues, ce qui a changé depuis la lecture précédente (D1049, D1050) |
| `sans_erreur`, `avec_erreur` | l'issue du traitement des clés |

### `passage_cible` et `passage_regle`

Une ligne par entité de destination, et une par règle (D1048, D1054) :

| L'entité | Ses champs | Ce qu'ils portent |
|---|---|---|
| `passage_cible` | `entite` ; `debut`, `fin` ; `nouvelles`, `non_modifiees`, `modifiees`, `supprimees` | l'adresse de l'entité de destination ; la validation, la phase 5 ; les compteurs de la destination |
| `passage_regle` | `regle`, `source`, `cible` ; `debut_mapping`, `debut_validation`, `fin` ; `champs_mappes`, `validations` ; `traitees`, `en_erreur` | la règle, d'où elle lit et où elle écrit ; les phases 3 et 4 ; l'instantané des champs alimentés et des validations ; les lignes traitées et en erreur |

Les trois jeux de compteurs n'ont aucun lien entre eux : l'erreur
d'une règle ne se compte ni sur l'origine, ni sur la destination. Voir
[les compteurs](../09-moteur/05-suivi.md#les-compteurs).

### `cle`, la table des clés d'origine

Une ligne par ligne d'origine connue (D1047) :

| Le champ | Ce qu'il porte |
|---|---|
| `source`, `valeur` ; l'identité, au sein du processus | l'entité source, et l'identité de la ligne d'origine, telle quelle |
| `partition` | la valeur de partition de la ligne (D1050) |
| `hash` | l'empreinte de la ligne lue, qui sert au seul compteur des lignes modifiées (D1049) |
| `statut` | l'issue de son dernier traitement : `sans_erreur` ou `avec_erreur` |
| `premiere_lecture`, `derniere_lecture`, `changement` | trois dates : la première et la dernière lecture, le dernier changement de statut |

La table n'est pas historisée : l'histoire d'une clé se lit dans la
suite de ses anomalies (D1059). Voir
[la table des clés d'origine](../09-moteur/05-suivi.md#la-table-des-clés-dorigine).

### `modele` et `anomalie_modele`

Le moteur garde chaque version du modèle que le connecteur lit dans la
source, et les anomalies que sa comparaison à la description relève
(D1053, D1057) :

| L'entité | Ses champs | Ce qu'ils portent |
|---|---|---|
| `modele` | `source`, `version` ; `date` ; `definition` ; `ecart` | une version du schéma lu pour une entité source : ses colonnes et leurs types, et l'écart avec la version précédente |
| `anomalie_modele` | `source`, `colonne`, `nature` ; `message` | une anomalie du modèle, pour un passage |

`nature` prend quatre valeurs :

| La valeur | Ce qu'elle dit |
|---|---|
| `completude` | une colonne du modèle n'est pas décrite |
| `description` | le type décrit ne se convertit pas depuis le type lu |
| `colonne_disparue` | une colonne décrite a disparu : l'entité est illisible |
| `identite` | l'identité n'est pas respectée : l'entité est illisible |

### `anomalie`, dans le fichier de détail

Les erreurs des enregistrements peuvent être très nombreuses : une
entrée par erreur, sur des tables de plusieurs millions de lignes.
Elles ne vont pas en base. Chaque passage a son fichier de détail, au
dossier interne de l'application, chiffré à la fin du passage (D2164,
D2171). Une anomalie y porte :

| Le champ | Ce qu'il porte |
|---|---|
| `source`, `cle` | l'entité source et la clé d'origine de la ligne |
| `phase` | la phase où l'erreur est tombée, de 1 à 5 (D1040) |
| `regle`, `entite` | la règle en cause, aux phases 3 et 4 ; l'entité de destination, à la phase 5 |
| `colonne`, `validation` | la colonne ou le champ en cause ; la règle de validation en cause |
| `message` | la nature de l'anomalie, en clair (D1057) |
| `valeurs` | les valeurs en cause |

La base ne garde de ces anomalies que leur compte, sur les lignes du
passage. Le fichier, sa protection et sa purge sont au chapitre 9 :
[le détail et sa rétention](../09-moteur/05-suivi.md#le-détail-et-sa-rétention).

## Les surfaces

Les surfaces du module sont celles du catalogue des composants,
posées sur ces entités (D666). Syncytium les fournit sous l'entrée
« migrations » du menu d'administration (D711) :

- **le tableau de bord `_migration[suivi]`**. Par processus de
  migration, il montre :
  - le dernier passage, son état et sa durée ;
  - les deux indicateurs, en chiffres clés ;
  - leur courbe au fil des passages ;
  - les compteurs du dernier passage, par entité et par règle ;
  - le rapport général, le nombre d'anomalies règle par règle (D2078,
    D2106) ;
- **les listes** : les passages ; dans un passage, ses entités
  sources, ses entités de destination, ses règles et leurs compteurs ;
  les anomalies du modèle ; les versions du modèle lu et leurs écarts ;
  la table des clés d'origine, que l'on cherche par clé, par statut ou
  par partition ;
- **le détail d'un passage** : ses anomalies, lues dans son fichier à
  la demande. Le fichier est déchiffré avant l'affichage (D2171). Les
  anomalies se filtrent par source, règle, phase, message,
  destinataire ou clé, tant que le fichier est gardé ;
- **l'histoire d'une clé** : la suite de ses anomalies, d'un passage à
  l'autre, dans les fichiers encore gardés (D1059) ;
- **les formulaires**, en consultation seule.

Dans l'entrepôt, l'administrateur ouvre le tableau de bord le matin.
Il y lit l'état du delta de deux heures, la courbe des deux
indicateurs depuis la mise en service, et les règles qui ont le plus
refusé cette nuit. Un clic sur une règle ouvre ses anomalies.

## Les opérations

### `migrate` et `reset_coverage`

Deux opérations du socle agissent sur une migration. Leurs fiches sont
au chapitre 6, [le catalogue](../06-operations/06-catalogue.md) :

| L'opération | Ce qu'elle fait |
|---|---|
| `migrate` | elle exécute un passage (D667). Elle se déclenche comme toute opération : par un bouton, à une échéance, par l'API |
| `reset_coverage(<entité source>)` | elle remet la dernière valeur parcourue d'une entité source au départ : le passage suivant la relit en entier (D881). Elle n'efface rien du module (D1030) |

Toutes deux sont au degré `administrator` (D701, D900). Le
propriétaire d'une migration est toujours l'administrateur : `migrate`
écrit dans les entités de l'application en passant outre leurs droits
d'action, tracé (D942, D1030).

Dans l'entrepôt, elles sont planifiées par le processus lui-même :

```yaml
    # Le delta de la nuit
    # La migration est déclenchée chaque nuit : elle relit les plages récentes des tables partitionnées et les autres
    # tables en entier.
    delta_nocturne:
      every: daily[02:00]
      operations: migrate
```

### Lancer, interrompre, relancer

L'administrateur pilote les passages depuis le module (D1077) :

- **il lance un passage**, hors de la planification ;
- **il l'interrompt**. Tant que le passage construit la base miroir,
  rien de l'application n'est touché. Pendant la bascule, le report
  des différences, l'interruption n'est plus possible ;
- **il le relance**. Rien ne se relance de soi-même : un arrêt du
  serveur pendant un passage le laisse interrompu, et tracé.

Il n'y a qu'un passage à la fois par migration. Ce que devient une
opération qui en trouve un autre en cours se déclare, par
`on_running:` (D1080). Voir
[un passage à la fois](../09-moteur/04-passage.md#un-passage-à-la-fois).

### La copie et la recharge

Deux gestes de l'exploitation touchent le module :

- **la copie d'un environnement** emporte `_migration` avec les
  données, sans les fichiers de détail (D1078, D2180) : voir
  [la copie d'un environnement](06-environnements.md#la-copie-dun-environnement) ;
- **la recharge d'une sandbox** recopie la base de l'origine : le
  module de la version à l'essai revient donc à l'état de celui de
  l'origine (D922).

## Une ligne refusée, d'un passage à l'autre

Un enregistrement qui ne respecte pas une règle n'entre pas dans
l'application. Il n'est pas mis de côté pour autant, dans une file que
quelqu'un devrait vider à la main (D1032) :

- **l'enregistrement refusé n'est pas enregistré** ;
- **les motifs de son refus sont gardés**, dans le détail du passage ;
- **le passage suivant le relit**, avec tout le reste : si la règle a
  changé, ou si la donnée a été corrigée à l'origine, il entre.

Chaque anomalie est un fait daté (D1059). L'histoire d'une clé se lit
donc dans la suite de ses faits : refusée pour une cause, refusée pour
une autre, enfin acceptée.

Dans l'entrepôt, supposons une ligne de commande qui cite un article
inconnu. Le passage de la nuit de lundi la refuse : l'anomalie part au
rapport du service concerné. Mardi, l'article est créé dans PMI. Le
passage de la nuit de mardi relit la ligne : elle entre. Personne n'a
eu à la « reprendre » : l'histoire de sa clé garde les deux faits, le
refus de lundi et l'acceptation de mardi.

La correction se fait toujours à l'origine. Une valeur corrigée à la
main dans l'application, sur un champ que la reprise alimente, cède au
passage suivant : la source fait foi (D1038). Voir
[la source fait foi](../09-moteur/04-passage.md#la-source-fait-foi).
