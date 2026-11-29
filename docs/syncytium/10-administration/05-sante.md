# La santé

> **La santé** est le tableau de bord de l'état de l'instance : sa
> disponibilité, sa charge, ses connecteurs, ses files. C'est l'accueil
> de l'administrateur dans l'application, tenu en temps réel
> ([glossaire](../../glossaire.md)).

Une application peut mal aller sans que personne ne s'en plaigne
encore : un disque qui se remplit, un connecteur qui ne répond plus, un
traitement de la nuit en échec. L'administrateur ne doit pas l'apprendre
d'un utilisateur. Syncytium lui donne donc deux choses, qui font sa
routine quotidienne : un tableau de bord, qui s'ouvre quand il entre
dans l'application, et un mail, qui lui rappelle les mêmes faits quand
il n'y entre pas. Ce fichier décrit le tableau de bord et l'ordre dans
lequel il se lit, son accès par l'API, les alertes, le mail des faits
marquants, puis la veille des CVE, qui les alimente tous deux. Les
décisions citées entre parenthèses renvoient au
[registre](../../conception.md).

## Le sommaire

- [L'accueil de l'administrateur](#laccueil-de-ladministrateur)
- [Ce que la santé montre, par priorité](#ce-que-la-santé-montre-par-priorité)
  - [La disponibilité et la charge](#la-disponibilité-et-la-charge)
  - [Les connecteurs](#les-connecteurs)
  - [Le reste du tableau](#le-reste-du-tableau)
- [En temps réel](#en-temps-réel)
- [La santé par l'API](#la-santé-par-lapi)
- [Les alertes](#les-alertes)
- [Le mail des faits marquants](#le-mail-des-faits-marquants)
- [La veille des CVE](#la-veille-des-cve)
  - [Ce que la veille relie](#ce-que-la-veille-relie)
  - [La déclaration](#la-déclaration)
  - [Dans le module d'administration](#dans-le-module-dadministration)

## L'accueil de l'administrateur

La routine quotidienne de l'administrateur tient en deux éléments
(D1452) :

- **le tableau de bord de la santé**, son accueil dans l'application :
  les principaux indicateurs et, derrière chacun, le détail des points
  à vérifier ;
- **un mail**, qui rappelle les indicateurs et les faits du tableau de
  bord : voir [le mail des faits marquants](#le-mail-des-faits-marquants).

La santé est la vue d'office du module d'administration (D731). Elle
réunit ce que le moteur sait de lui-même : ses statuts, ses files
d'attente, ses sessions actives, ses connecteurs.

## Ce que la santé montre, par priorité

Tout ne se regarde pas avec la même urgence. Le tableau de bord range
ses indicateurs dans l'ordre où il faut les lire (D1452, D1453) :

| Le rang | L'indicateur | Ce qu'il dit |
|---|---|---|
| 1 | la disponibilité et la charge | l'application répond-elle, et avec quelle marge |
| 2 | les connecteurs, et l'instance passive | chaque système tiers répond-il |
| 3 | les passages de la nuit | la reprise des données s'est-elle bien déroulée |
| 4 | les erreurs et les avertissements | ce que le journal a relevé depuis la veille |
| 5 | les CVE à traiter | les avis de sécurité qui concernent l'instance |
| 6 | les sauvegardes | la dernière archive, et sa date |
| 7 | les tickets ouverts | ce que les utilisateurs ont signalé |

### La disponibilité et la charge

C'est la première chose à lire (D1453). Elle réunit :

- **la disponibilité** : l'application répond, ses sessions sont
  servies ;
- **la charge de la machine** : le processeur et le disque, mesurés par
  le moteur ;
- **la congestion** : les files d'attente, les appels refusés pour
  dépassement de la limite, les tâches en attente.

Ces mesures se lisent comme une marge. Syncytium vise une petite
entreprise : une vingtaine d'utilisateurs simultanés, des bases de
quelques gigaoctets, un seul serveur (D15). La charge se rapporte à
cette référence.

### Les connecteurs

Chaque connecteur de l'environnement expose une méthode `ping()`, que
le moteur appelle à la fréquence de son `every:` (D621). Son statut
paraît à la santé, en feu tricolore. Deux choses s'y ajoutent :

- **un connecteur appelé en clair** est mis en évidence. Un
  connecteur peut déroger au chiffrement de ses échanges, par
  `unencrypted:` ; cette dérogation ne dort jamais dans un fichier :
  elle se relit chaque matin (D901) ;
- **l'état de l'instance passive**, quand une réplication est
  déclarée : son retard, son dernier passage (D731). Voir
  [l'instance passive](06-environnements.md#linstance-passive).

Dans l'entrepôt (le cas 5), la santé montre sept connecteurs :
l'entrepôt, la base de PMI, la base miroir, le dossier des plans, le
géocodage, l'authentification et le mail sortant. Aucun passif n'y
paraît : l'entrepôt n'en déclare pas.

### Le reste du tableau

- **les passages de la nuit** : l'état du dernier passage de chaque
  migration, et ses rejets. Dans l'entrepôt, c'est le delta de deux
  heures et, le dimanche, la relecture complète. Le détail est au
  [module `_migration`](09-migration.md) ;
- **les CVE à traiter** : leur nombre, quand la veille est active
  (D1451). Voir [la veille des CVE](#la-veille-des-cve) ;
- **les instances de sandbox** : le registre de celles qui existent,
  avec leur origine, leur taille et leur dernier usage (D912). Voir
  [la sandbox et ses instances](06-environnements.md#la-sandbox-et-ses-instances).

Quand un indicateur n'a pas de matière, le tableau le dit : la
sauvegarde ou la veille d'un environnement qui ne les déclare pas est
dite « non disponible », jamais passée sous silence (D1476).

## En temps réel

La santé n'a pas de période de rafraîchissement (D732) :

- **l'état pousse** : dès qu'un statut change, l'écran le montre ;
- **l'`every:` d'un connecteur rythme la mesure**, jamais l'affichage :
  un `ping()` toutes les cinq minutes donne un statut vieux de cinq
  minutes au plus, affiché à l'instant où il change.

## La santé par l'API

Le même état est servi par l'API (D731). Un outil de supervision
externe peut ainsi interroger l'instance, comme il interroge les autres
serveurs de l'entreprise (D1454) :

- il s'authentifie par un compte technique ;
- cette ouverture vers l'extérieur paraît au dossier d'architecture
  technique, comme tout flux de l'instance.

Le contrat de cette API est au chapitre 13.

## Les alertes

La santé se consulte ; une alerte, elle, vient chercher
l'administrateur. L'instance alerte dans ces situations (D1454) :

| Ce qui alerte | La décision |
|---|---|
| la charge dépasse la marge | D1453 |
| un connecteur ne répond plus, et l'application passe en page de maintenance | D626, D627 |
| le retard de l'instance passive dépasse son seuil | D731 |
| une version dépréciée est encore appelée | D742 |
| un avis de sécurité nouveau concerne l'instance | D1451 |
| un ticket reste sans mise à jour | D1366 |

Le canal d'alerte est le mail. C'est pourquoi l'application ne démarre
que si l'envoi d'un mail à l'administrateur est possible : la condition
indispensable, décrite au chapitre 9 avec
[la position de sécurité](../09-moteur/08-disponibilite.md#la-position-de-sécurité).

## Le mail des faits marquants

> **Le mail des faits marquants** est le résumé d'exploitation que
> Syncytium envoie aux administrateurs, au rythme que chacun choisit
> ([glossaire](../../glossaire.md)).

Le mail est le rappel du tableau de bord (D733, D1452). Il résume la
période écoulée :

- les utilisateurs connectés ;
- les erreurs et les avertissements du journal ;
- les changements de l'état de santé, et leur évolution au fil de la
  journée ;
- les connecteurs appelés en clair (D901) ;
- les CVE nouvelles de la période et le total restant, quand la veille
  est active (D1451) ;
- la suppression prochaine d'une instance de sandbox restée inactive,
  annoncée la veille (D912) ;
- la bascule d'une version, avec ses écarts (D2139).

La liste reste ouverte. Trois règles l'encadrent :

- **les destinataires sont les administrateurs**, et eux seuls (D738,
  D748) ;
- **chacun règle son rythme dans son profil** : une fois par jour, ou à
  sa convenance. Le rythme s'écrit comme un `every:`, la clé des
  calendriers : `daily[08:00]`, par exemple, pour chaque jour à huit
  heures (D748) ;
- **le mail est un template du socle**, que la configuration peut
  redéfinir ; il part par le connecteur `smtp` (D733).

Dans l'entrepôt, les membres du groupe `administration` le reçoivent.
Les CVE n'y paraissent pas : la veille n'y est pas déclarée.

## La veille des CVE

> **Un avis de sécurité** est ce que le projet Syncytium publie, par
> version du moteur : la qualification d'une ou de plusieurs CVE, leur
> gravité pour Syncytium, et la version qui corrige
> ([glossaire](../../glossaire.md)).

### Ce que la veille relie

Une CVE est l'entrée d'un référentiel public de vulnérabilités. La
chercher n'est pas l'affaire de l'instance : la veille se fait au dépôt
du source de Syncytium, par son outillage (D924, D1431). Le projet
publie ensuite, pour chaque version du moteur, un fichier d'avis de
sécurité, signé. L'instance lit ce résultat :

- elle vérifie la signature du fichier ;
- elle le compare à son moteur, et aux bibliothèques que déclarent ses
  hooks ;
- elle montre ce qui la concerne, et notifie l'administrateur d'un
  avis nouveau.

Lire ce fichier dit au projet qu'une instance existe, et quelle version
elle fait tourner. Aussi la veille est-elle désactivée par défaut :
elle demande l'autorisation de l'administrateur (D1431). Sans
connexion vers l'extérieur, l'administrateur dépose le fichier à la
main.

La veille n'installe rien. La mise à jour du moteur reste une
opération à part, que l'on déclenche : voir
[la mise à jour du moteur](10-commandes.md#la-mise-à-jour-du-moteur).

### La déclaration

La veille se déclare à l'environnement, par le bloc
`security_advisories:` (D1444). Aucun cas du dépôt ne l'écrit :
l'exemple est d'illustration.

```yaml
# La veille des avis de sécurité
# L'adresse du fichier d'avis publié pour le core, par une variable du déploiement, et le rythme de lecture.
security_advisories:
  url: ${SYNCYTIUM_ADVISORIES_URL}
  every: 1d
```

| La clé | Ce qu'elle porte |
|---|---|
| `url:` | l'adresse du fichier d'avis, par une variable du déploiement |
| `every:` | le rythme de lecture |

Le bloc vaut autorisation : absent, la veille n'est pas reliée ;
présent, l'administrateur l'a autorisée.

### Dans le module d'administration

Le module d'administration a une entrée pour la veille (D1445). Elle
montre :

- le fichier d'avis, tel qu'il a été lu ;
- la date de la dernière lecture ;
- les avis qui concernent le moteur et les bibliothèques des hooks ;
- un bouton qui lance la lecture sans attendre le rythme déclaré : un
  acte d'administration, tracé.

Les CVE à traiter sont les avis qui concernent l'instance et dont la
version correctrice n'est pas encore installée. Leur nombre paraît à la
santé, et décroît à la mise à jour du moteur (D1451).
