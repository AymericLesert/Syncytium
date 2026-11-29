# Ce que l'administration livre à la documentation

> **La facette documentation** est ce qu'un composant livre à chaque
> documentation générée : chaque type de composant décline dans chaque
> type de document, Syncytium assemble
> ([glossaire](../../glossaire.md)).

Syncytium génère neuf documentations à partir de la configuration et
de l'instance. L'administration et l'exploitation y tiennent une place
à part : une documentation entière leur est consacrée, le guide
d'exploitation, et presque toutes les autres leur doivent quelque
chose, une page des versions, une table des environnements, un
chapitre de la journalisation. Ce fichier montre ce que
l'administration donne à chacune des neuf (D1158, D1159), puis ce que
donne le module `_migration`, dont la facette suit le module (D2010).
Les documentations elles-mêmes, leur plan et leur génération, sont au
chapitre 12. Les décisions citées entre parenthèses renvoient au
[registre](../../conception.md).

## Le sommaire

- [La facette de l'administration](#la-facette-de-ladministration)
  - [Les neuf documentations](#les-neuf-documentations)
  - [La fonctionnelle](#la-fonctionnelle)
  - [Le dictionnaire de la donnée](#le-dictionnaire-de-la-donnée)
  - [La réglementation](#la-réglementation)
  - [Le projet et le support](#le-projet-et-le-support)
  - [La documentation du développeur](#la-documentation-du-développeur)
  - [Le D.A.T.](#le-dat)
  - [Le guide d'exploitation](#le-guide-dexploitation)
  - [La maintenance, les risques et les améliorations](#la-maintenance-les-risques-et-les-améliorations)
  - [La promotionnelle](#la-promotionnelle)
- [La documentation, servie et produite](#la-documentation-servie-et-produite)
- [La facette du module `_migration`](#la-facette-du-module-_migration)
  - [Ce qu'il donne, documentation par documentation](#ce-quil-donne-documentation-par-documentation)
  - [Le dictionnaire de la donnée : le chapitre de la reprise](#le-dictionnaire-de-la-donnée--le-chapitre-de-la-reprise)

## La facette de l'administration

### Les neuf documentations

C'est la rubrique de l'administration dans la matrice de
[documentation.md](../../documentation.md), § 13. Ses neuf colonnes
sont écrites. Elles se lisent ici dans l'ordre de leur rang :

| Le rang | La documentation | La colonne | Ce que l'administration y donne |
|---|---|---|---|
| 1 | la fonctionnelle | 1 | le profil de l'utilisateur, le cycle de vie d'une donnée, les notes de version |
| 2 | le dictionnaire de la donnée | 2 | les tables de Syncytium, signalées |
| 3 | la réglementation | 5 | la journalisation des accès, les dépendances |
| 4 | le projet et le support | 8 | la page des versions, l'installation |
| 5 | la documentation du développeur | 3 | le compte technique, les versions servies |
| 6 | le D.A.T. | 4 | les environnements, les variables, les journaux |
| 7 | le guide d'exploitation | 9 | tout : c'est la documentation de l'administrateur |
| 8 | la maintenance, les risques et les améliorations | 7 | les risques d'infrastructure, de sécurité et de continuité |
| 9 | la promotionnelle | 6 | la sandbox de démonstration |

### La fonctionnelle

La fonctionnelle décrit ce que l'utilisateur touche. De
l'administration, elle ne garde que cela :

- **son profil** : sa langue, la réception des notifications par mail
  (D1228) ;
- **le cycle de vie d'une donnée** : la suppression désactive sans
  effacer (D137) ; la réactivation est l'acte d'un administrateur
  (D903) ;
- **les notes de version**.

Les scénarios d'administration, les migrations, la sandbox, la
rotation des clés, les sauvegardes, n'y sont pas : ils relèvent du
guide d'exploitation (D1206).

### Le dictionnaire de la donnée

- **les environnements et les connecteurs de stockage n'y sont pas** :
  ils sont au guide d'exploitation (D1251) ;
- **les tables de Syncytium y figurent, signalées** (D1292) : la
  version, `user`, les tables de la reprise, les compteurs de la
  télémétrie ;
- **le tableau de bord « telemetry »** du module d'administration
  montre les mêmes chiffres que le chapitre des usages du dictionnaire
  (D736, D1288).

### La réglementation

- **le chapitre de la journalisation des accès** décrit l'entité
  d'audit et ses surfaces, au degré `administrator` (D702 à D704,
  D1336) ;
- **le chapitre de la sécurité** porte les dépendances du moteur et
  des hooks, calculées à l'instance (D924, D1337) ;
- **la frontière des deux nettoyages** y est dite : le nettoyage aux
  fichiers et aux traces, l'anonymisation aux enregistrements (D1334) ;
- **le délégué à la protection des données et le contact** viennent
  du projet (D1330).

### Le projet et le support

- **la page des versions** : les statuts par dossier, les dates
  d'ingestion et de promotion lues au registre des versions, les
  essais refusés et leur cause (D1350, D1357) ;
- **`syncytium init`**, l'installation (D1358, D1360) ;
- **le profil de l'utilisateur** : ses tickets, et l'alerte régulière
  qu'il règle (D1366) ;
- **la notification des tickets** au groupe désigné (D1372).

### La documentation du développeur

Le développeur est le technicien, qui consomme les API. Il y lit :

- **le compte technique et sa clé** : le mécanisme est dit, jamais la
  valeur ; c'est l'administrateur qui la remet (D1397) ;
- **l'épinglage d'une version d'API**, et sa bascule, tracée (D98) ;
- **les versions servies** : la dernière production et les versions à
  l'essai ; une production dépassée répond encore, avec un en-tête de
  dépréciation (D1418, D1419) ;
- **la trace des envois sortants**, et sa rétention au nettoyage
  (D1422).

### Le D.A.T.

Le dossier d'architecture technique décrit ce à quoi l'application est
reliée. L'administration lui donne :

- **la table des environnements** : leur nature, leur rôle, la version
  servie, leurs relations, dont `syncytium copy` (D1427) ;
- **l'adresse et le port servis**, et les variables du déploiement
  (D1427) ;
- **le fichier des variables**, créé par `syncytium init`, et les
  secrets chiffrés (D1429, D902) ;
- **les journaux**, par niveau (D343) ;
- **la veille des CVE**, sur autorisation de l'administrateur (D1431) ;
- **les ouvertures vers l'extérieur** : l'outil de supervision qui
  interroge l'API de la santé, le puits des journaux (D1454).

### Le guide d'exploitation

Le guide d'exploitation explique l'installation, la configuration, la
supervision et les opérations de maintenance (D1134). C'est l'écho de
ce chapitre pour une instance donnée : les mêmes gestes, avec les noms
de l'instance. Il a quatre parties :

| La partie | Ce qu'elle porte | La décision |
|---|---|---|
| installer, configurer | `syncytium init` ; chaque variable décrite, et où obtenir sa valeur ; les environnements, les connecteurs sans leurs secrets, le journal, le nettoyage, le calendrier des opérations | D1442, D1447 |
| les procédures | treize fiches, sur un plan unique | D1450 |
| la supervision quotidienne | la santé en accueil et sa priorité, le mail des faits marquants, les alertes, le journal | D1452 à D1454 |
| le dépannage | le catalogue des erreurs du moteur, dans la langue technique ; le mode safe, le dernier recours | D1459, D1460 |

Une fiche de procédure suit toujours le même plan : quand et qui ; le
geste ou la commande, avec les noms de l'instance ; ce qui se passe ;
ce qui est tracé ; ce qui peut mal tourner. Les treize fiches (D1450) :

- la promotion d'une version ;
- la sandbox ;
- la copie d'un environnement ;
- la sauvegarde ;
- la restauration d'une instance ;
- la restauration d'un enregistrement ;
- la rotation des clés ;
- les secrets ;
- la relecture de la reprise ;
- l'arrêt et le redémarrage, avec le mode safe ;
- la mise à jour du moteur ;
- la synchronisation entre instances ;
- la vérification d'une sauvegarde.

Une fiche dont la configuration manque le dit : la procédure est
« non disponible », jamais « sans objet », et la fiche nomme la clé
qui la rendrait disponible (D1476). Le guide de l'entrepôt (le cas 5)
porte ainsi trois fiches non disponibles : sauvegarder, vérifier une
sauvegarde, synchroniser. L'entrepôt ne déclare ni `backup:`, ni
`replication:`.

### La maintenance, les risques et les améliorations

- **les améliorations** se lisent au degré `administrator` : le
  concepteur et l'administrateur les voient avec les responsables
  métier (D1492) ;
- **les risques** : l'administrateur y lit la part de
  l'infrastructure, de la sécurité et de la continuité : la
  disponibilité et la charge, les CVE à traiter, le passif, la
  sauvegarde (D1490) ;
- **les demandes d'évolution** du support, par statut (D1370, D1495) ;
- **les seuils de la télémétrie**, des réglages dynamiques (D740).

### La promotionnelle

- **la sandbox de démonstration** et sa recharge, un geste
  d'administration (D922, D1505) ;
- **le tableau de bord de la santé**, parmi les écrans que Syncytium
  montre de lui-même (D1509).

## La documentation, servie et produite

La documentation est un service de l'application, que l'administration
règle comme les autres :

- **elle se lit dans l'application**, à la version servie et dans la
  langue du profil (D1138, D1144) ;
- **une édition se prépare** par un `manager` ou un `administrator`
  (D1142) ;
- **une commande la produit hors de l'application** :
  `syncytium document`, avec l'environnement et la documentation
  voulue, l'une des neuf (D1167). Voir
  [la liste des commandes](10-commandes.md#la-liste-des-commandes) ;
- **la complétude se mesure, elle ne refuse pas** : le seuil est à la
  discrétion du concepteur (D1221).

## La facette du module `_migration`

Le module `_migration` est décrit dans
[le module `_migration`](09-migration.md). Il est interne, sous le
menu d'administration : la plupart des documentations n'en disent
rien, et deux en tirent beaucoup.

### Ce qu'il donne, documentation par documentation

| La documentation | Ce que le module y donne |
|---|---|
| la fonctionnelle | rien : ses surfaces et ses scénarios relèvent du guide d'exploitation (D1206). Son effet passe par les entités de l'application : un champ « repris de » son système d'origine (D1198), une anomalie dans la zone d'analyse d'un champ (D1216) |
| le dictionnaire de la donnée | le chapitre « Reprise des données », en six sections (D1302) : voir plus bas |
| la réglementation | la reprise est un traitement d'origine du registre, par règle, quand elle écrit un champ marqué (D1317) ; le rapport des anomalies par mail est un destinataire externe, même anonymisé (D1065) ; le détail des passages a sa rétention (D1892) |
| le projet et le support | rien |
| la documentation du développeur | rien : ses entités ne sont pas exposées à l'API du technicien |
| le D.A.T. | la relation de la production vers le staging : le module est emporté par la copie d'un environnement (D1078, D1427) |
| le guide d'exploitation | les passages et leurs rapports ; `migrate` et `reset_coverage` ; l'état du dernier passage au tableau de bord de la santé (D1302, D1452) |
| la maintenance, les risques et les améliorations | la famille de risques « la reprise » : la couverture et les compteurs, les anomalies et les rejets, leur tendance (D1490) |
| la promotionnelle | rien : dans la démonstration, le jeu de données entre par l'import (D1504) |

### Le dictionnaire de la donnée : le chapitre de la reprise

Le dictionnaire dit d'où vient chaque donnée. Pour une application
qui reprend ses données, il porte un chapitre « Reprise des données »,
en six sections (D1302). Quatre se calculent au dépôt, depuis la
configuration ; deux demandent l'instance :

| La section | D'où elle vient |
|---|---|
| la migration déclarée : la base d'origine, le mode, le rythme des passages | la configuration |
| les sources : par table d'origine, sa description, son identité, ses colonnes lues et écartées | la configuration |
| les règles : par règle, la source, la cible, les champs alimentés, le rapport | la configuration |
| le graphe de la source à la cible, dans les deux sens : par colonne d'origine les champs qu'elle alimente, par champ la règle qui l'alimente (D1186) | la configuration |
| le modèle lu et ses versions, avec leurs écarts (D1053) | l'instance |
| les passages : le dernier, la couverture et la complétude, la table des clés d'origine par statut (D862, D1047) | l'instance |

Les sections de l'instance se lisent aux droits du lecteur (D1249).
La frontière avec le guide d'exploitation est nette :

- **le dictionnaire** dit d'où vient la donnée, et où en est la
  correspondance ;
- **le guide d'exploitation** dit comment lancer `migrate` et
  `reset_coverage`, lire les rapports, régler la rétention.

Une version sans reprise n'a pas ce chapitre ; une version à
plusieurs migrations a une section par migration. Ce que la migration
déclarée donne elle-même aux neuf documentations est au chapitre 8 :
[ce que la migration livre à la documentation](../08-migration/10-documentation.md).
