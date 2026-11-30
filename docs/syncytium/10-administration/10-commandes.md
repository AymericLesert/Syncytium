# Les commandes de `syncytium`

> **Une commande** est un geste de l'exploitation lancé hors de
> l'application, sur la machine de l'instance : `syncytium`, suivi du
> nom du geste ([glossaire](../../glossaire.md)).

Presque toute l'administration se fait dans l'application, par le
module d'administration. Quelques gestes ne le peuvent pas : installer
une application qui n'existe pas encore, chiffrer un secret avant le
premier démarrage, restaurer une instance qui ne répond plus. Ceux-là
se lancent sur la machine, par une commande. Les commandes ont été
décidées une à une, chacune avec son besoin, et sont décrites dans le
chapitre de leur sujet. Ce fichier les réunit : pourquoi elles
existent, ce qu'elles ont en commun, leur liste entière, puis les
trois gestes qui encadrent la vie d'une instance : son installation,
son lancement, et la mise à jour de son moteur (D2098). Les décisions citées entre
parenthèses renvoient au [registre](../../conception.md).

## Le sommaire

- [Pourquoi des commandes](#pourquoi-des-commandes)
- [Ce que les commandes ont en commun](#ce-que-les-commandes-ont-en-commun)
- [La liste des commandes](#la-liste-des-commandes)
- [L'installation, en une ligne](#linstallation-en-une-ligne)
- [Le lancement d'une instance](#le-lancement-dune-instance)
- [La mise à jour du moteur](#la-mise-à-jour-du-moteur)
- [Les commandes d'une instance](#les-commandes-dune-instance)

## Pourquoi des commandes

Un geste devient une commande pour l'une de ces trois raisons :

| La raison | Les gestes |
|---|---|
| l'application n'existe pas encore, ou ne répond plus | l'installation ; la restauration d'une sauvegarde (D751) |
| le geste touche ce que l'application ne doit pas porter en clair | chiffrer un secret, le relire (D708) |
| le geste porte sur une instance entière, ou sur le dépôt | la rotation des clés, la copie d'un environnement, les instances d'une sandbox, la documentation, une langue à traduire, la rétro-conception |

Certains gestes ont les deux visages : la recharge d'une sandbox se
fait par la commande ou depuis le module d'administration (D921).

## Ce que les commandes ont en commun

Toutes les commandes se lisent de la même façon :

```bash
syncytium <commande> [<geste>] [<arguments>] [--<option>]
```

- **le premier mot nomme la commande** : `copy`, `rotate`, `document` ;
- **une commande qui réunit plusieurs gestes les nomme ensuite** :
  `sandbox list`, `sandbox reload` ;
- **les arguments se donnent dans l'ordre, sans nom**. Quand il y en a
  deux, la source vient avant la cible : `copy production staging`
  copie la production vers le staging ; `language fr pt` part du
  français pour préparer le portugais ;
- **une option commence par `--`**, et vient après les arguments :
  `--version`, `--language` ;
- **quand la matière ne tient pas en quelques mots, la commande prend
  un fichier** : `retro monapp.yml`.

Les gestes qui modifient l'instance sont tracés : la rotation des
clés, la copie d'un environnement, la recharge d'une sandbox.

## La liste des commandes

| La commande | Ce qu'elle fait | Où la lire |
|---|---|---|
| `syncytium init` | l'installation : elle récupère le moteur, ingère la configuration, crée l'instance et le fichier des variables d'environnement (D1360, D1429) | [plus bas](#linstallation-en-une-ligne) |
| `syncytium encrypt <variable> <valeur>` | elle chiffre un secret et l'enregistre au fichier des variables (D708) | [les deux commandes](../09-moteur/07-secrets.md#les-deux-commandes) |
| `syncytium decrypt <variable>` | elle rend la valeur d'un secret, pour une vérification (D708) | [les deux commandes](../09-moteur/07-secrets.md#les-deux-commandes) |
| `syncytium rotate` | la rotation des clés : tout ce que l'instance tient chiffré est rechiffré sous la clé courante (D730) | [la rotation des clés](../09-moteur/07-secrets.md#la-rotation-des-clés) |
| `syncytium copy <source> <cible>` | la copie d'un environnement vers un autre (D1080) | [la copie d'un environnement](06-environnements.md#la-copie-dun-environnement) |
| `syncytium sandbox list` | la liste des instances de sandbox (D912) | [les quatre gestes](06-environnements.md#les-quatre-gestes) |
| `syncytium sandbox remove <version>` | la suppression d'une instance | [les quatre gestes](06-environnements.md#les-quatre-gestes) |
| `syncytium sandbox prune` | la suppression des instances inactives | [les quatre gestes](06-environnements.md#les-quatre-gestes) |
| `syncytium sandbox reload <version>` | la recharge d'une version à l'essai (D922) | [les quatre gestes](06-environnements.md#les-quatre-gestes) |
| `syncytium document <environnement> <documentation>` | l'édition d'une documentation, l'une des neuf, pour un environnement ; `--version` et `--language` choisissent la version et la langue (D1167) | [la documentation](../../documentation.md) |
| `syncytium language <référence> <souhaitée>` | le catalogue des textes du moteur à traduire, pour une langue qu'il ne porte pas (D1465) | [les langues](../01-configuration/03-arbre.md) |
| `syncytium retro <fichier>` | la rétro-conception d'une application existante, depuis la description de sa base (D2030) | [la rétro-conception](../08-migration/08-retro-conception.md) |

La restauration d'une sauvegarde est une commande elle aussi (D751) :
voir [la restauration](07-sauvegarde.md#la-restauration).

## L'installation, en une ligne

L'installation tient en une seule ligne de commande, la même pour
toutes les instances et toutes les versions de Syncytium (D1447,
D1450) :

```bash
syncytium init
```

Elle part du projet, tel que le concepteur l'a écrit, et fait quatre
choses (D1360, D1429) :

| Le geste | Ce qu'il fait |
|---|---|
| elle lit `from:` | la première clé de `syncytium.yml` nomme le format de la configuration : la commande récupère le moteur qui le parle |
| elle ingère la configuration | la description est contrôlée et convertie, comme à tout dépôt d'une version |
| elle crée l'instance | la base, avec son modèle |
| elle crée le fichier des variables d'environnement | toutes les variables que la configuration cite y sont, nommées exactement, à renseigner |

Le fichier des variables n'est jamais un modèle à recopier : un modèle
s'oublie, ou se recopie avec une faute dans un nom. La commande le
construit depuis la configuration (D1429). Pour l'entrepôt (le cas 5),
il porte dix-neuf variables, dont quatre confidentielles : les mots de
passe des deux bases et du mail sortant, et le secret de
l'authentification. Les confidentielles sont demandées, puis chiffrées
aussitôt : aucune ne reste en clair dans le fichier (D902).

Une variable qu'une version ultérieure ajoute se signale au démarrage,
manquante. Le chapitre « installer » du guide d'exploitation donne la
ligne pour l'instance, avec ses prérequis (D1447).

## Le lancement d'une instance

Une instance d'exécution est un serveur que sert un démarrage de
Syncytium : elle fait fonctionner une version de la description. Un
poste informatique peut en porter plusieurs : chaque lancement dit donc
ce qu'il lance (D2208, D2219, D2224, D2234).

| Ce que le lancement précise | Ce que cela veut dire |
|---|---|
| la version `latest` | la dernière version de production. L'instance suit toujours la version la plus élevée : dès qu'une version plus récente est déposée, elle l'ingère, et migre ses données s'il le faut |
| une version nommée | cette version-là. C'est obligatoire pour une version `beta` ou `preproduction` : chacune a son instance. Une version de production antérieure à la dernière se lance aussi par son numéro : elle fonctionne par la compatibilité ascendante, pour vérifier un comportement |
| le nom de l'instance | un nom libre, donné en paramètre d'appel : `Prod`, `UAT`, `MonApp` |

Le lancement ne nomme pas l'environnement : la version le précise, par
son statut (D2236). Le fichier du statut nomme l'environnement de ses
versions : voir
[le dossier des versions](../01-configuration/03-arbre.md).

Dans l'entrepôt (le cas 5), la production se lance sur `latest` : elle
sert la 1.0.0.0, et suivra la version qui lui succédera. La version à
l'essai se lance par son numéro, 1.0.0.1 : elle tourne sur le staging.

Ce que l'instance fait d'une version déposée est au chapitre 9 :
[le démarrage d'une version](../09-moteur/02-ingestion.md).

## La mise à jour du moteur

Deux choses se mettent à jour dans une instance, et pas de la même
façon (D17) :

| Ce qui se met à jour | Comment |
|---|---|
| la description de l'application | à chaud : déposer une version suffit, le moteur l'ingère sans s'arrêter |
| le moteur lui-même | jamais de lui-même : par une procédure de migration technique, que l'on déclenche |

Le moteur est distribué par un dépôt public. Il ne se met pas à jour
tout seul : chaque installation décide de son moment. Les instances
d'un même moteur ne sont donc pas toutes à la même version.

Ce qui invite à le mettre à jour, c'est la veille des CVE : un avis de
sécurité dit quelle version du moteur corrige une vulnérabilité, et le
nombre d'avis à traiter décroît à la mise à jour. Voir
[la veille des CVE](05-sante.md#la-veille-des-cve).

## Les commandes d'une instance

Le guide d'exploitation d'une instance donne ses commandes avec ses
propres noms. Pour l'entrepôt, qui a deux environnements et une
version à l'essai :

```bash
syncytium init                                       # l'installation
syncytium encrypt ENTREPOT_PASSWORD "…"              # chiffrer le mot de passe de la base
syncytium rotate                                     # la rotation des clés
syncytium copy production staging                    # les données de la production au staging
syncytium sandbox reload v1.0.0.1                    # la recharge de la version à l'essai
syncytium document production <documentation>        # l'édition d'une documentation
```
