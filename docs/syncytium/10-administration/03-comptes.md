# Les comptes

> **Un compte** est l'identité sous laquelle une personne ou un
> programme entre dans l'application. L'entité système `user` le porte,
> avec ses groupes et ses modules
> ([glossaire](../../glossaire.md)).

La configuration décrit les possibles : les groupes, leurs degrés, les
modules. Elle ne dit jamais qui est dans quel groupe. Cela, c'est
l'administrateur qui le règle, en base, dans le module
d'administration : la configuration déclare la structure,
l'administration affecte les personnes (D341). Ce fichier suit la vie
d'un compte : l'entité qui le porte, d'où il vient selon le mode
d'authentification, ce que l'administrateur lui affecte, puis son
quotidien quand l'application gère elle-même les mots de passe,
l'invitation, l'oubli, le verrouillage. Il finit par trois gestes plus
rares : changer une adresse, fusionner deux comptes, couper une
session. Le chapitre 7 dit comment un compte entre ; celui-ci dit
comment on le tient. Les décisions citées entre parenthèses renvoient
au [registre](../../conception.md).

## Le sommaire

- [L'entité système `user`](#lentité-système-user)
  - [Ses champs](#ses-champs)
  - [Ce que l'administrateur y modifie](#ce-que-ladministrateur-y-modifie)
- [D'où viennent les comptes](#doù-viennent-les-comptes)
- [Les affectations](#les-affectations)
  - [Les groupes et les modules](#les-groupes-et-les-modules)
  - [Le groupe retiré de la configuration](#le-groupe-retiré-de-la-configuration)
  - [Le compte technique](#le-compte-technique)
- [Le quotidien d'un compte local](#le-quotidien-dun-compte-local)
  - [L'invitation](#linvitation)
  - [Le mot de passe oublié](#le-mot-de-passe-oublié)
  - [Le verrouillage](#le-verrouillage)
  - [Les mails du socle](#les-mails-du-socle)
- [Le changement d'adresse](#le-changement-dadresse)
- [La fusion de deux comptes](#la-fusion-de-deux-comptes)
- [Les sessions](#les-sessions)

## L'entité système `user`

Les comptes sont les enregistrements d'une entité, `user`. Elle est
définie, construite et maintenue par Syncytium : le concepteur ne la
déclare jamais (D719). Elle vit dans le module `_administration`.

### Ses champs

| Le champ | Son type | Ce qu'il porte |
|---|---|---|
| `login` | un texte, marqué `rgpd: personal` | l'identifiant de connexion ; en local, il est la clé d'unicité du compte (D82) |
| `email` | une adresse, marquée `rgpd: personal` | l'adresse du compte |
| `first_name`, `last_name` | des textes, marqués `rgpd: personal` | le prénom et le nom ; le libellé du compte les réunit |
| `language` | une référence | la langue de l'utilisateur, qui donne aussi son fuseau (D217–D225) |
| `theme` | une référence | le thème choisi, parmi ceux que l'application montre |
| `account_type` | un énuméré : `technical`, `internal`, `customer` | le type du compte : technique, utilisateur interne, client (D77) |
| `origin` | une référence | le connecteur d'authentification d'où vient le compte (D713) |
| `status` | un énuméré : `active`, `banned`, `locked` | l'état du compte : actif, banni par l'administrateur, verrouillé après des échecs (D714, D720) |
| `admin` | un booléen | la désignation individuelle d'un administrateur (D712) |
| `password` | un mot de passe | pour un compte local seulement ; il ne se relit jamais (D463) |
| `groups` | une association avec les groupes | les groupes du compte (D341) |
| `modules` | une association avec les modules | les modules affectés au compte (D416) |

Trois règles accompagnent l'entité :

- **l'identité d'un compte est un identifiant interne**, stable et
  jamais exposé (D82, D142). Le login ou l'adresse peuvent changer, le
  compte reste le même ;
- **l'entité est historisée** : on sait qui a donné quel droit, et
  quand ;
- **ses lectures vont à l'audit** : ses champs sont des données
  personnelles.

### Ce que l'administrateur y modifie

Tout dépend de l'origine du compte (D713, D719) :

- **un compte local** se modifie en entier : c'est l'administrateur qui
  le crée ;
- **un compte venu d'un annuaire** est en lecture seule : l'annuaire
  est maître du nom, de l'adresse, du login. Trois champs restent à la
  main de l'administrateur, parce que l'annuaire ne les connaît pas :
  `admin`, `modules` et `status`.

## D'où viennent les comptes

Le mode d'authentification décide de la source des comptes. Il tient à
la classe du connecteur `authentication` de l'environnement (D713) :

| La classe | D'où viennent les comptes | Ce que l'administrateur édite |
|---|---|---|
| `local` | l'administrateur les crée et les affecte à la main | tout |
| `azure_ad` | de l'annuaire : chaque groupe de l'application est associé à un ou plusieurs groupes de l'annuaire, dont les membres deviennent les comptes | les seuls champs hors annuaire |
| `sso`, `keycloak` | du fournisseur d'identité, de la même façon (D716) | les seuls champs hors annuaire ; le mot de passe n'est pas géré par l'application |
| `none` | il n'y a qu'un utilisateur, celui par défaut : il appartient au groupe par défaut, au degré `administrator` (D759) | rien : aucun compte à gérer |

Deux familles de connecteurs coopèrent ici (D692, D633) :
`authentication` vérifie qui se présente ; `directory` fournit la
lecture des groupes et de leurs membres. L'annuaire ne s'écrit jamais
depuis l'application.

L'entrepôt (le cas 5) se connecte par Microsoft 365 :

```yaml
# L'authentification
# Microsoft 365 : les utilisateurs se connectent avec leur compte de l'entreprise ; l'affectation aux groupes reste un
# acte d'administration.
authentication:
  class: azure_ad
  parameters:
    tenant: ${AZURE_TENANT}
    client_id: ${AZURE_CLIENT_ID}
    client_secret*: ${AZURE_CLIENT_SECRET}
```

Ses comptes viennent donc d'Entra : l'administrateur de l'entrepôt ne
crée personne, et ne connaît aucun mot de passe. À l'opposé, la banque
(le cas 4) tourne sur le poste informatique d'un foyer, avec la classe
`none` : un seul utilisateur, aucun compte à tenir.

L'association d'un groupe de l'application à un groupe de l'annuaire se
saisit dans le module d'administration, jamais dans la configuration :
réorganiser les accès ne demande pas de déployer une version (D1788).
Elle est décrite au chapitre 7 :
[l'entrée par les groupes](../07-securite/02-groupes.md#lentrée-par-les-groupes).

## Les affectations

### Les groupes et les modules

Un compte reçoit deux sortes d'affectations, toutes deux en base
(D341) :

- **ses groupes** : le groupe porte le degré, et donc ce que le compte
  peut faire. Un compte sans groupe entre au degré `reader` : il lit
  la documentation publique, rien d'autre (D1793, D1794) ;
- **ses modules** : l'affectation à un module ouvre son menu. Elle
  n'étend jamais un droit (D416).

Avec un annuaire, les groupes viennent de lui : l'administrateur ne les
affecte pas à la main. Les modules et la désignation d'un
administrateur restent des actes locaux (D717).

Dans l'entrepôt, un acheteur arrive dans l'entreprise. Le service
informatique l'ajoute au groupe Entra des achats, et au groupe Entra de
l'entrepôt. À sa première connexion, son compte existe, dans le groupe
`achats`. L'administrateur de l'entrepôt n'a rien eu à faire.

### Le groupe retiré de la configuration

Une version peut retirer un groupe de `groups.yml`. Les comptes qui y
étaient affectés ne sont pas touchés pour autant (D747) :

- **le groupe est désactivé**, non supprimé : ses affectations
  dorment ;
- **le geste est réversible** : si une version suivante le déclare de
  nouveau, il se réactive, avec ses membres ;
- **la purge est un acte d'administration**, jamais automatique :
  l'administrateur seul efface un groupe désactivé et ses
  affectations.

### Le compte technique

Un programme qui appelle l'API le fait sous un compte technique. Ce
compte suit les mêmes règles que les autres (D746) : il appartient à
des groupes, qui bornent ce qu'il lit et ce qu'il écrit. Sa clé d'API
est créée et révoquée par l'administration (D692). Le contrat de
l'API, la clé et sa rotation sont au chapitre 13.

## Le quotidien d'un compte local

Ce qui suit ne vaut que pour la classe `local`. Avec un annuaire ou un
fournisseur d'identité, le mot de passe n'est pas géré par
l'application : l'invitation, l'oubli et le verrouillage sont leur
affaire (D720).

Les trois délais de ce quotidien sont des paramètres du connecteur
d'authentification, déclarés à l'environnement (D1805). Aucun cas du
dépôt n'emploie la classe `local` : l'exemple est d'illustration.

```yaml
# L'authentification
# Les comptes sont créés dans l'application, qui garde leurs mots de passe hachés.
authentication:
  class: local

  # Les paramètres de la classe
  # Les deux bornes de la session, puis le verrouillage et l'invitation du compte local.
  parameters:
    duration: 8h
    limit: 7d
    lockout: 5
    cooldown: 15min
    invitation: 48h
```

| Le paramètre | Ce qu'il règle |
|---|---|
| `duration`, `limit` | les deux bornes de la session : voir [la session](../07-securite/03-entree.md#la-session) |
| `lockout` | le nombre d'échecs de connexion qui verrouille le compte |
| `cooldown` | l'attente au bout de laquelle un compte verrouillé se déverrouille seul |
| `invitation` | la durée de validité d'un lien d'invitation ou de réinitialisation |

<p align="center"><img src="schemas/compte-local.svg" alt="Le quotidien d'un compte local"></p>

Le quotidien d'un compte local, de sa création à son verrouillage :
l'invitation, le secret que l'utilisateur définit lui-même, les échecs
comptés (D720).

### L'invitation

Un compte local naît sans mot de passe (D720) :

- l'administrateur crée le compte, et l'application envoie un lien à
  durée limitée ;
- l'utilisateur suit le lien et définit lui-même son secret ;
- tant que l'invitation n'est pas honorée, le compte n'entre pas.

L'administrateur ne connaît donc jamais le mot de passe d'un autre : il
ne le saisit pas, et ne peut pas le relire (D463).

### Le mot de passe oublié

Deux chemins mènent au même lien de réinitialisation, à durée limitée
(D720) :

- **l'utilisateur** le demande lui-même ;
- **l'administrateur** le force, par l'opération `renew` : le compte
  devra changer de mot de passe (D714).

Dans les deux cas, c'est un lien qui part, jamais une valeur.

### Le verrouillage

Après `lockout` échecs de connexion, le compte passe à l'état
`locked` (D720). Il se déverrouille de deux façons :

- **par l'attente** : au bout de `cooldown`, le compte redevient
  actif ;
- **par l'administrateur**, qui le déverrouille sans attendre.

Chaque échec est tracé. Le verrouillage ne se confond pas avec le
bannissement : `banned` est une décision de l'administrateur, par
l'opération `ban`, et ne se lève pas avec le temps (D714).

### Les mails du socle

L'invitation, la réinitialisation et la validation d'un changement
d'adresse sont des mails que Syncytium fournit (D723) :

- ce sont des templates du socle, écrits dans la langue de
  l'utilisateur ;
- ils partent par le connecteur `smtp` de l'environnement ;
- la configuration de l'application peut les redéfinir.

## Le changement d'adresse

Changer l'adresse d'un compte ne change pas le compte : son
identifiant interne demeure, avec ses droits et son historique (D82).
Deux chemins existent (D721) :

| Qui change l'adresse | Comment | La vérification |
|---|---|---|
| l'utilisateur, depuis son profil | il saisit la nouvelle adresse | une double validation, en chaîne : un clic depuis l'ancienne adresse, puis une validation depuis la nouvelle |
| l'administrateur | il modifie la fiche du compte | aucune : le changement est direct, et tracé |

Le chemin de l'administrateur sert quand l'ancienne adresse n'est plus
joignable. C'est un acte privilégié : il se trace avec son motif.

## La fusion de deux comptes

Il arrive qu'une même personne ait deux comptes : un compte local créé
avant le raccordement à l'annuaire, puis le compte venu de l'annuaire.
L'administrateur les fusionne (D722) :

- il désigne **le survivant**, qui garde ses droits et ses
  affectations ;
- l'autre compte est **désactivé**, jamais supprimé ;
- **les historiques du compte désactivé ne sont pas rattachés** au
  survivant. Cette perte éventuelle est assumée : les traces passées
  ne sont pas réécrites.

## Les sessions

Les sessions d'un compte se voient dans le module d'administration, et
se coupent (D693). La révocation est un acte d'administration : elle
déconnecte l'utilisateur, qui devra se ré-authentifier. Après avoir
banni un compte, l'administrateur peut ainsi couper ses sessions, sans
attendre leur expiration.

Les bornes de la session, ce qu'elle garde et ce qu'elle ne fige
jamais sont au chapitre 7 :
[la session](../07-securite/03-entree.md#la-session).
