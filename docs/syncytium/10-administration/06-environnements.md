# Les environnements

> **Un environnement** est un cadre d'exécution hermétique de
> l'application : la production, où l'on travaille ; le staging, où
> l'on essaie ; la préproduction, où une version s'homologue ; l'instance
> passive, qui attend en secours. Chacun a ses connecteurs, ses journaux
> et ses secrets
> ([glossaire](../../glossaire.md)).

Une application ne vit pas en un seul exemplaire. À côté de celui où
l'entreprise travaille, il en faut un pour essayer une version sans
rien risquer, parfois un autre pour l'homologuer avant de la servir à
tous, et parfois un dernier, prêt à prendre le relais si le premier
tombe. Ces exemplaires se ressemblent, mais ne doivent jamais
se mélanger : un essai n'envoie pas de mail à un vrai client. Le
chapitre 1 dit comment un environnement s'écrit ; celui-ci dit comment
on les fait vivre ensemble. Il présente leur nature, puis les trois
liens qui les unissent : la sandbox, où une version à l'essai reçoit une
copie des données ; la copie d'un environnement vers un autre, à la
demande ; et la réplication vers une instance passive. Les décisions
citées entre parenthèses renvoient au
[registre](../../conception.md).

## Le sommaire

- [Les environnements d'une instance](#les-environnements-dune-instance)
  - [Quatre natures](#quatre-natures)
  - [Les installations et leurs instances](#les-installations-et-leurs-instances)
  - [Ce qui est propre à chacun](#ce-qui-est-propre-à-chacun)
- [La sandbox et ses instances](#la-sandbox-et-ses-instances)
  - [L'instance survit à l'arrêt](#linstance-survit-à-larrêt)
  - [La suppression est un geste](#la-suppression-est-un-geste)
  - [Les quatre gestes](#les-quatre-gestes)
- [La copie d'un environnement](#la-copie-dun-environnement)
- [L'instance passive](#linstance-passive)
  - [Le passif est dormant](#le-passif-est-dormant)
  - [Les quatre modes](#les-quatre-modes)
  - [La déclaration](#la-déclaration)
  - [Les mêmes versions, des deux côtés](#les-mêmes-versions-des-deux-côtés)
  - [La bascule](#la-bascule)

## Les environnements d'une instance

### Quatre natures

| L'environnement | Son rôle | Les versions qu'il sert |
|---|---|---|
| la production active | le quotidien : l'entreprise y travaille | celles du statut `production` |
| le staging | l'essai : une version s'y éprouve avant d'être promue | celles du statut `beta` |
| la préproduction | l'homologation : la version en passe d'être servie à tous y reçoit son dernier contrôle | celles du statut `preproduction` |
| l'instance passive | le secours : elle prend le relais si la production tombe | les mêmes que la production |

Le lien entre un statut de versions et son environnement s'écrit : le
fichier du statut le nomme, par `environment:` (D805). Dans l'entrepôt
(le cas 5), les versions `beta` s'exécutent sur le staging :

```yaml
# Les versions beta s'exécutent sur l'environnement de développement.
environment: staging

# Chaque dossier nommé vM.m.i.b qui porte un version.yml est une version beta.
versions:
  - ~{v[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+/version\.yml}
```

La préproduction est facultative : un projet qui s'en passe promeut ses
versions de `beta` à `production` (D2237, D2238). L'entrepôt a deux
environnements, sans préproduction ni instance passive :

```yaml
# L'environnement de production
production: ~{production/production.yml}

# L'environnement de développement
staging: ~{staging/staging.yml}
```

Une installation n'a pas toujours tout cela. La banque (le cas 4)
tourne sur le poste informatique d'un foyer : elle n'a qu'un
environnement, `home`.

Les liens entre les environnements, ceux que ce fichier décrit :

```mermaid
%%{init: {"flowchart": {"curve": "stepAfter"}}}%%
flowchart LR
    P["la production<br/>les versions en service"]
    S["le staging<br/>la sandbox des versions beta"]
    R["la préproduction<br/>la version à homologuer"]
    I["l'instance passive<br/>dormante"]
    A["une archive<br/>la sauvegarde"]
    P -- "l'origine d'une beta, copiée d'office" --> S
    P -- "syncytium copy, à la demande" --> S
    P -- "une copie de la base" --> R
    P -- "la réplication" --> I
    P -- "la sauvegarde" --> A
```

La sauvegarde a son fichier : [la sauvegarde](07-sauvegarde.md).

### Les installations et leurs instances

> **Une installation** est Syncytium mis en place pour un
> environnement : la production, la préproduction, le staging. **Une
> instance d'exécution** est un serveur que sert un démarrage de
> Syncytium : elle fait fonctionner une version de la description
> ([glossaire](../../glossaire.md)).

Un environnement ne tourne pas dans le même serveur qu'un autre. Chaque
démarrage de Syncytium sert une instance d'exécution. Il y a une
installation par environnement, et une installation a une ou plusieurs
instances (D2208, D2219, D2221) :

| L'installation | Ses instances d'exécution |
|---|---|
| la production | une instance sur `latest`, la dernière version de production ; au besoin, une autre sur une version de production antérieure |
| la préproduction | une instance sur la version en passe d'être homologuée, au statut `preproduction` (D2237, D2238) |
| le staging | une instance par version `beta` : chacune a la sienne, sur sa copie de la base |

Une version de production antérieure fonctionne par le mécanisme de
compatibilité ascendante. Elle n'a pas sa propre base : elle travaille
sur celle de la production, qui reste à la forme de la dernière
version, et les règles de migration traduisent entre les deux. Ce
n'est pas un fonctionnement cible : il sert à vérifier si un
comportement était conforme dans une ancienne version.

Cette séparation protège la production : une version à l'essai qui
s'emballe ne touche pas le serveur où l'entreprise travaille. Le
lancement d'une instance dit donc sa version, qui précise son
environnement, et lui donne un nom (D2234) : voir
[le lancement d'une instance](10-commandes.md#le-lancement-dune-instance).

Dans l'entrepôt, cela fait deux installations, d'une instance
chacune : la production, qui sert la 1.0.0.0, et le staging, où la
version 1.0.0.1 est à l'essai.
Y intégrer une préproduction demanderait de créer une troisième
installation.

### Ce qui est propre à chacun

Un environnement est hermétique. Il a en propre (D342, D343, D617) :

- **ses connecteurs** : sa base, son service de mail, son annuaire.
  Tous les connecteurs que la version emploie doivent être décrits dans
  chaque environnement, ce que l'ingestion vérifie ;
- **son journal**, avec son niveau : voir
  [les journaux](08-journaux.md) ;
- **ses secrets et sa clé de chiffrement** : la clé dépend de
  l'environnement et de la machine. Ce qui est chiffré pour l'un ne se
  lit pas dans l'autre ;
- **son nettoyage**, ses dossiers, son adresse.

C'est ce qui rend l'essai sûr. Le staging de l'entrepôt déclare ses
propres connecteurs : le concepteur y met ceux dont il a besoin, et y
remplace ceux qui ne doivent pas agir pour de vrai (D911). L'écriture
de chaque clé est au chapitre 1 :
[les clés d'un environnement](../01-configuration/03-arbre.md#les-clés-dun-environnement).

## La sandbox et ses instances

> **La sandbox** est l'environnement fermé où une version `beta`
> fonctionne : celui que le statut `beta` désigne. Une version au statut
> `preproduction` fonctionne de même en sandbox
> ([glossaire](../../glossaire.md)).

Une version à l'essai ne travaille pas sur les données de la
production. À son dépôt, Syncytium copie d'office la base de son
origine dans la sandbox, et la porte à la version à l'essai. Ce
mécanisme est au chapitre 9 :
[la sandbox](../09-moteur/02-ingestion.md#la-sandbox). Chaque version
à l'essai a ainsi son instance, lancée sur la base copiée pour elle
(D2208, D2238). La préproduction fonctionne de la même façon, sur une
copie de la base de production. Reste à dire comment cette instance vit, et comment elle
disparaît.

### L'instance survit à l'arrêt

Une sandbox doit pouvoir être montée vite, essayée, essayée encore.
Son instance survit donc à l'arrêt de l'application (D912) :

- relancer l'application ne recopie rien, et ne remigre rien ;
- le coût de la mise en service se paie une fois.

### La suppression est un geste

L'instance ne disparaît jamais par surprise. Deux chemins seulement la
suppriment (D912) :

- **la commande de l'administrateur**, qui la supprime nommément ;
- **la rétention d'inactivité** : une instance que personne n'a
  utilisée depuis `sandbox.retention`, sept jours par défaut, est
  supprimée d'office. La suppression est annoncée la veille, dans
  [le mail des faits marquants](05-sante.md#le-mail-des-faits-marquants).

`sandbox.retention` est un réglage dynamique : l'administrateur
l'allonge, depuis le module d'administration, le temps d'une mise au
point qui dure.

Syncytium connaît toutes les instances créées. Leur registre, avec
l'origine, la taille et le dernier usage de chacune, paraît à
[la santé](05-sante.md#le-reste-du-tableau).

### Les quatre gestes

Quatre gestes se font en commande. Dans l'entrepôt, pour la version
1.0.0.1 à l'essai :

```bash
syncytium sandbox list                 # les instances : l'origine, la taille, le dernier usage
syncytium sandbox remove v1.0.0.1      # la suppression d'une instance
syncytium sandbox prune                # la suppression des instances inactives au-delà de sandbox.retention
syncytium sandbox reload v1.0.0.1      # la recharge : les données reviennent à celles de l'origine
```

La recharge est le plus courant. Un essai use ses données ; la
recharge recopie la base de l'origine, et rejoue ce que la mise en
service avait fait (D922). C'est un geste de l'administrateur, tracé :
il se fait par la commande, ou depuis le module d'administration
(D921). Elle ne vaut que pour une version `beta` : une version en
production ne se recharge pas.

## La copie d'un environnement

Il arrive que l'on veuille, au staging, les données du jour de la
production : pour reproduire une anomalie, ou préparer une formation.
La copie d'un environnement le fait, par une commande (D1080) :

```bash
syncytium copy production staging
```

La base de la source est copiée vers la cible. Ce que la copie
emporte, et ce qu'elle laisse :

| Ce que la base contient | Copié | La décision |
|---|---|---|
| les données de l'application | oui | D1078 |
| le module `_migration` : la table des clés d'origine, les versions du modèle lu, les lignes d'exécution, leurs compteurs et leurs indicateurs | oui | D1078 |
| le module `_assistance` : les tickets | oui | D1387 |
| le détail des anomalies des passages, qui vit dans des fichiers | non | D2180 |

Emporter `_migration` a une raison : le passage suivant du staging
repart de l'état de la production, au lieu de tout relire. La cible
connaît le nombre d'anomalies de chaque passage, pas leur liste.

Deux environnements n'ont pas la même clé de chiffrement. Les valeurs
chiffrées que la copie emporte sont donc rechiffrées sous la clé de la
cible (D915) : voir
[la rotation des clés](../09-moteur/07-secrets.md#la-rotation-des-clés).
La copie est un acte tracé.

## L'instance passive

> **La réplication** est la copie des données de la production active
> vers l'instance passive ([glossaire](../../glossaire.md)).

Une panne du serveur arrête l'entreprise. Pour s'en prémunir, une
instance peut en doubler une autre : la production active sert, la
passive suit, et prend le relais le jour où il le faut (D114). Aucun
cas du dépôt n'en déclare : les exemples de cette section sont
d'illustration.

### Le passif est dormant

L'instance passive ne sert rien pendant la vie normale : ni lecture,
ni écran (D724). Elle reçoit, et attend.

### Les quatre modes

La réplication a quatre modes (D724, D725, D1534) :

| Le mode | Ce qui est copié, et comment | Le retour vers l'actif |
|---|---|---|
| `disabled` | rien : il n'y a pas de passif. C'est le défaut | — |
| `brut` | l'instance entière, à intervalle régulier : la base, les fichiers des entités, les fichiers de configuration | non |
| `differential` | la base, par le mécanisme propre à la base ou à l'infrastructure ; Syncytium synchronise les fichiers des entités et de configuration | non |
| `synchronous` | chaque écriture, au fil de l'eau : elle est enregistrée, transmise au passif, puis effacée de l'attente une fois son exécution confirmée | oui |

Le retour vers l'actif est ce que l'on fait après une bascule, quand
l'ancien serveur revient : lui rendre ce que le passif a reçu
entre-temps. Seul le mode `synchronous` le permet : il rejoue les
écritures enregistrées.

Dans tous les modes, la réplication porte sur la base et sur les
fichiers, ensemble (D164). En mode `synchronous`, ce qui est transmis
est la forme sérialisée de chaque enregistrement, et les fichiers
suivent de même (D744).

### La déclaration

La réplication se déclare dans le fichier de l'environnement passif,
par `replication:` (D726). La forme courte suffit pour dire qu'il n'y
en a pas :

```yaml
# La réplication
# Aucune : il n'y a pas d'instance passive.
replication: disabled
```

La forme longue porte le mode et, sauf pour `synchronous`, le rythme :

```yaml
# La réplication
# La copie entière de l'instance, chaque nuit à deux heures.
replication:
  mode: brut
  every: daily[02:00]
```

```yaml
# La réplication
# La base se réplique par son propre mécanisme ; Syncytium synchronise les fichiers, tous les quarts d'heure.
replication:
  mode: differential
  every: 15min
```

```yaml
# La réplication
# Chaque écriture est transmise à l'instance passive : un flux continu, sans rythme à déclarer.
replication:
  mode: synchronous
```

### Les mêmes versions, des deux côtés

L'actif et le passif sont toujours aux mêmes versions, avec les mêmes
configurations (D744). La réplication ne traduit jamais d'une version
à une autre.

Une montée de version est donc couverte par les trois modes (D724) :

- en `brut`, la copie suivante l'emporte ;
- en `differential`, les fichiers de configuration synchronisés la
  portent ;
- en `synchronous`, la migration est transmise comme une écriture
  parmi les autres.

### La bascule

La bascule vers le passif est manuelle : c'est le client qui la
décide, en cas de coupure (D114). Elle reste un acte d'exploitation.
Deux choses l'aident :

- **le retard du passif se surveille** : il paraît à la santé, avec le
  dernier passage, et une alerte part au-delà d'un seuil (D731) ;
- **la marque de version que la base porte**, l'estampille, dit à la
  bascule où en est la base du passif : voir
  [l'estampille](../09-moteur/02-ingestion.md#lestampille).
