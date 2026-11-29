# L'administration et l'exploitation

> **L'administration** réunit les actes qui règlent une application en
> service sans toucher à sa description : les comptes, les
> affectations, les réglages, la supervision. **L'exploitation** réunit
> ce qui tient l'instance en état de servir : ses environnements, ses
> sauvegardes, ses journaux, ses commandes
> ([glossaire](../../glossaire.md)).

Les huit premiers chapitres disent ce que le concepteur écrit, et le
neuvième ce que le moteur en fait. Reste le plus long : la vie de
l'application, une fois en service. Un collaborateur arrive, un autre
part ; un traitement de la nuit échoue ; un disque se remplit ; une
version s'essaie avant d'être servie à tous ; un jour, le serveur
tombe. Rien de cela ne s'écrit dans la description, et tout cela
demande quelqu'un. Ce chapitre dit ce que cette personne fait, et avec
quoi. Il commence dans l'application, par le module que Syncytium
donne à l'administrateur. Il passe ensuite autour d'elle : les
environnements, la sauvegarde, les journaux. Il finit par deux outils,
le module qui suit les reprises de données et les commandes, puis par
ce que tout cela donne à la documentation. L'entrepôt (le cas 5) reste
le fil rouge des exemples. Les décisions citées entre parenthèses
renvoient au [registre](../../conception.md).

## Le sommaire

1. L'administration et l'exploitation
   - [Les deux faces](#les-deux-faces)
   - [La doctrine](#la-doctrine)
   - [La carte du chapitre](#la-carte-du-chapitre)
   - [Ce qui quitte le chapitre](#ce-qui-quitte-le-chapitre)
   - [Les décisions](#les-décisions)
2. [Le module d'administration](02-module.md)
   - [Un module comme les autres](02-module.md#un-module-comme-les-autres)
   - [La double garde](02-module.md#la-double-garde)
   - [Les entrées du menu](02-module.md#les-entrées-du-menu)
   - [Les réglages](02-module.md#les-réglages)
   - [Les actes réservés au module](02-module.md#les-actes-réservés-au-module)
   - [Chaque acte est tracé](02-module.md#chaque-acte-est-tracé)
3. [Les comptes](03-comptes.md)
   - [L'entité système `user`](03-comptes.md#lentité-système-user)
   - [D'où viennent les comptes](03-comptes.md#doù-viennent-les-comptes)
   - [Les affectations](03-comptes.md#les-affectations)
   - [Le quotidien d'un compte local](03-comptes.md#le-quotidien-dun-compte-local)
   - [Le changement d'adresse](03-comptes.md#le-changement-dadresse)
   - [La fusion de deux comptes](03-comptes.md#la-fusion-de-deux-comptes)
   - [Les sessions](03-comptes.md#les-sessions)
4. [La supervision des tâches](04-taches.md)
   - [Ce que la supervision montre](04-taches.md#ce-que-la-supervision-montre)
   - [Agir sur une tâche](04-taches.md#agir-sur-une-tâche)
   - [Agir sur la file entière](04-taches.md#agir-sur-la-file-entière)
   - [Invalider un résultat gardé](04-taches.md#invalider-un-résultat-gardé)
   - [Chaque action porte son motif](04-taches.md#chaque-action-porte-son-motif)
5. [La santé](05-sante.md)
   - [L'accueil de l'administrateur](05-sante.md#laccueil-de-ladministrateur)
   - [Ce que la santé montre, par priorité](05-sante.md#ce-que-la-santé-montre-par-priorité)
   - [En temps réel](05-sante.md#en-temps-réel)
   - [La santé par l'API](05-sante.md#la-santé-par-lapi)
   - [Les alertes](05-sante.md#les-alertes)
   - [Le mail des faits marquants](05-sante.md#le-mail-des-faits-marquants)
   - [La veille des CVE](05-sante.md#la-veille-des-cve)
6. [Les environnements](06-environnements.md)
   - [Les environnements d'une instance](06-environnements.md#les-environnements-dune-instance)
   - [La sandbox et ses instances](06-environnements.md#la-sandbox-et-ses-instances)
   - [La copie d'un environnement](06-environnements.md#la-copie-dun-environnement)
   - [L'instance passive](06-environnements.md#linstance-passive)
7. [La sauvegarde et la restauration](07-sauvegarde.md)
   - [Ce qu'une sauvegarde contient](07-sauvegarde.md#ce-quune-sauvegarde-contient)
   - [La déclaration](07-sauvegarde.md#la-déclaration)
   - [Au module d'administration](07-sauvegarde.md#au-module-dadministration)
   - [La restauration](07-sauvegarde.md#la-restauration)
   - [Vérifier une sauvegarde](07-sauvegarde.md#vérifier-une-sauvegarde)
   - [Les bibliothèques d'applications](07-sauvegarde.md#les-bibliothèques-dapplications)
8. [Les journaux et le nettoyage](08-journaux.md)
   - [Un journal par environnement](08-journaux.md#un-journal-par-environnement)
   - [Qui lit le journal](08-journaux.md#qui-lit-le-journal)
   - [Ce que le journal porte](08-journaux.md#ce-que-le-journal-porte)
   - [Le throttling](08-journaux.md#le-throttling)
   - [Le nettoyage des fichiers](08-journaux.md#le-nettoyage-des-fichiers)
   - [Les durées de garde, en une table](08-journaux.md#les-durées-de-garde-en-une-table)
   - [La profondeur de l'historique](08-journaux.md#la-profondeur-de-lhistorique)
9. [Le module `_migration`](09-migration.md)
   - [Le principe](09-migration.md#le-principe)
   - [Le modèle](09-migration.md#le-modèle)
   - [Les surfaces](09-migration.md#les-surfaces)
   - [Les opérations](09-migration.md#les-opérations)
   - [Une ligne refusée, d'un passage à l'autre](09-migration.md#une-ligne-refusée-dun-passage-à-lautre)
10. [Les commandes de `syncytium`](10-commandes.md)
    - [Pourquoi des commandes](10-commandes.md#pourquoi-des-commandes)
    - [Ce que les commandes ont en commun](10-commandes.md#ce-que-les-commandes-ont-en-commun)
    - [La liste des commandes](10-commandes.md#la-liste-des-commandes)
    - [L'installation, en une ligne](10-commandes.md#linstallation-en-une-ligne)
    - [Le lancement d'une instance](10-commandes.md#le-lancement-dune-instance)
    - [La mise à jour du moteur](10-commandes.md#la-mise-à-jour-du-moteur)
    - [Les commandes d'une instance](10-commandes.md#les-commandes-dune-instance)
11. [Ce que l'administration livre à la documentation](11-documentation.md)
    - [La facette de l'administration](11-documentation.md#la-facette-de-ladministration)
    - [La documentation, servie et produite](11-documentation.md#la-documentation-servie-et-produite)
    - [La facette du module `_migration`](11-documentation.md#la-facette-du-module-_migration)

## Les deux faces

Tenir une application en service demande deux sortes de gestes, qui
ne se font pas au même endroit :

| | Administrer | Exploiter |
|---|---|---|
| ce que c'est | régler l'application pour ceux qui s'en servent | tenir l'instance en état de servir |
| les sujets | les comptes, les affectations, les réglages, les tâches, la santé | les environnements, la sauvegarde, les journaux, l'installation |
| où cela se fait | dans l'application, par le module d'administration | autour d'elle : dans les fichiers des environnements, et par des commandes |
| où cela s'enregistre | en base | dans la configuration technique, et sur la machine |
| ce qu'il faut pour y toucher | le degré `administrator` | l'accès à la machine et au dépôt |

```mermaid
%%{init: {"flowchart": {"curve": "stepAfter"}}}%%
flowchart LR
    subgraph D["dans l'application"]
        M["le module d'administration<br/>les comptes, les réglages,<br/>les tâches, la santé"]
        G["le module _migration<br/>le suivi des reprises"]
    end
    subgraph A["autour de l'application"]
        E["les environnements<br/>la production, le staging, le passif"]
        S["la sauvegarde<br/>et la restauration"]
        J["les journaux<br/>et le nettoyage"]
        C["les commandes<br/>de syncytium"]
    end
    AD["l'administrateur"]
    AD -- "administre" --> M
    AD -- "suit" --> G
    AD -- "exploite" --> E
    AD -- "exploite" --> S
    AD -- "exploite" --> J
    AD -- "lance" --> C
```

Dans une petite entreprise, les deux faces reviennent souvent à la
même personne, et cette personne est souvent le concepteur lui-même.
Le chapitre dit donc « l'administrateur » pour celui qui fait le
geste, quel que soit son métier : le concepteur est un administrateur.
Ce qui les sépare n'est pas la personne, c'est le lieu du geste, et ce
qu'il faut pour le faire.

Dans l'entrepôt, un seul groupe porte le degré `administrator`,
`administration`. Ses membres créent les affectations, suivent la
reprise de la nuit et lisent la santé le matin. L'installation, les
variables d'environnement et les deux environnements, la production et
le staging, relèvent du prestataire informatique de l'entreprise, avec
le concepteur.

## La doctrine

Quatre principes traversent le chapitre :

- **les actes d'administration vivent en base, jamais dans le dépôt**
  (D341). La configuration décrit les possibles : les groupes, les
  modules, les réglages. L'administration affecte et ajuste. Les deux
  mondes ne se mélangent pas : donner un droit à quelqu'un ne demande
  pas une nouvelle version ;
- **le degré `administrator` garde les gestes** (D699, D701). Il est
  porté par le groupe, et c'est un plancher : aucune déclaration ne
  peut ouvrir un geste d'administration à un degré moindre ;
- **l'administration est une application Syncytium** (D408, D666,
  D710). Ses entités et ses écrans sont des entités et des surfaces
  comme les autres : le socle est le premier client de son propre
  mécanisme ;
- **expliciter plutôt que subir en silence**. Un acte d'administration
  laisse toujours une trace, avec son motif (D62). Ce qui manque se
  dit : une sauvegarde non déclarée paraît « non disponible », elle ne
  disparaît pas du tableau (D1476). Et un refus de démarrer s'explique
  toujours (D745).

## La carte du chapitre

Le chapitre se lit par question :

| La question | Le fichier |
|---|---|
| Par où l'administrateur entre-t-il, et qu'y trouve-t-il ? | [le module d'administration](02-module.md) |
| Comment arrive un compte, et comment le tient-on ? | [les comptes](03-comptes.md) |
| Un traitement a échoué cette nuit : que faire ? | [la supervision des tâches](04-taches.md) |
| L'application va-t-elle bien, ce matin ? | [la santé](05-sante.md) |
| Où essayer une version, et comment doubler la production ? | [les environnements](06-environnements.md) |
| Comment revenir à hier ? | [la sauvegarde et la restauration](07-sauvegarde.md) |
| Que s'est-il passé, et combien de temps le garde-t-on ? | [les journaux et le nettoyage](08-journaux.md) |
| Où en est la reprise des données ? | [le module `_migration`](09-migration.md) |
| Que tape-t-on sur la machine ? | [les commandes](10-commandes.md) |
| Que retrouve-t-on de tout cela dans la documentation ? | [la facette](11-documentation.md) |

## Ce qui quitte le chapitre

Le chapitre dit ce que l'on fait de l'application en service. Ce sur
quoi ces gestes s'appuient est décrit ailleurs :

- **au chapitre 1, la configuration** : l'écriture des clés d'un
  environnement, `logging:`, `cleanup:`, `replication:`
  ([les clés d'un environnement](../01-configuration/03-arbre.md#les-clés-dun-environnement)) ;
- **au chapitre 6, les opérations** : ce qu'est une tâche, et les
  fiches des opérations de l'administrateur, `renew`, `ban`, la
  délégation, `restore`, `migrate`, `reset_coverage` (D1748, D1757) ;
- **au chapitre 7, les droits et la sécurité** : les groupes et les
  degrés, l'entrée, la session, l'entité d'audit et les actes
  privilégiés (D693, D702 à D704) ;
- **au chapitre 9, le moteur** : le compte de secours et le mode safe,
  les secrets et la rotation des clés, la migration de version,
  l'exécution d'un passage, la position de sécurité (D718, D730, D801,
  D1077) ;
- **vers le chapitre 11, la télémétrie** : le tableau de bord
  « telemetry », la calibration des seuils, la détection des usages
  anormaux (D43, D736, D740) ;
- **vers le chapitre 12, la documentation** : le guide d'exploitation
  comme document, son plan et sa génération (D1134) ;
- **vers le chapitre 13, les API** : le contrat de l'API de la santé,
  la clé d'un compte technique et sa rotation (D692).

## Les décisions

Ce chapitre repose sur les décisions de la famille « l'administration
et l'exploitation », constituée à son ouverture, le 29/11/2026 (D2202), et écrit d'un trait (D2215).
Il vient de deux artefacts préparatoires : `administration.md`, pour
les actes d'administration et l'exploitation, et `migration.md`, pour
le module `_migration` (D1028, D2010). La famille compte 71 décisions
au registre :
D15–D17, D56–D57, D60–D62, D112–D114, D164, D181–D184, D343, D573, D666, D668, D709–D713, D717, D719–D729, D731–D732, D738, D744, D747–D748, D751, D800, D907–D910, D912, D926, D1028, D1030–D1031, D1070, D1073, D1078, D1387, D1444–D1445, D1451–D1453, D1534, D1789, D1810–D1811, D2010, D2018, D2098, D2208.
