# Le module d'administration

> **Le module d'administration** (`_administration`) est le module
> interne par lequel l'administrateur règle l'application en service :
> les comptes, les réglages, la supervision. Syncytium le construit et
> le maintient ; il exige le degré `administrator`
> ([glossaire](../../glossaire.md)).

Une application en service demande des gestes que sa description ne
porte pas : donner un compte à un nouvel arrivant, couper une session,
allonger un délai, relancer un traitement de la nuit. Ces gestes ne
passent ni par un fichier, ni par une nouvelle version. Ils se font
dans l'application elle-même, par un module que Syncytium fournit à
toutes les applications. Ce fichier le présente : ce qu'il est, qui y
entre, ce que son menu propose, les réglages qui s'y surchargent, les
actes qu'il est seul à porter, et la trace qu'il en garde. Les
décisions citées entre parenthèses renvoient au
[registre](../../conception.md).

## Le sommaire

- [Un module comme les autres](#un-module-comme-les-autres)
- [La double garde](#la-double-garde)
- [Les entrées du menu](#les-entrées-du-menu)
- [Les réglages](#les-réglages)
  - [Statiques et dynamiques](#statiques-et-dynamiques)
  - [Les réglages dynamiques du socle](#les-réglages-dynamiques-du-socle)
  - [Ce qui ne se règle pas ici](#ce-qui-ne-se-règle-pas-ici)
- [Les actes réservés au module](#les-actes-réservés-au-module)
- [Chaque acte est tracé](#chaque-acte-est-tracé)

## Un module comme les autres

Le module d'administration n'a rien de spécial : c'est une application
Syncytium (D710). Il est fait des mêmes pièces que les modules du
concepteur :

- **un module**, avec son menu ;
- **des entités**, que le moteur alimente ou que l'administrateur
  modifie : les comptes, les sessions, l'audit ;
- **des surfaces** du catalogue : des listes, des formulaires, des
  tableaux de bord.

Syncytium est ainsi le premier client de son propre mécanisme (D408,
D666). Rien ne s'ajoute après coup : la supervision, les alertes et les
rapports naissent du modèle.

Une chose le distingue pourtant : aucune configuration ne le déclare.
C'est un **module interne**, servi par Syncytium. Son nom commence par
`_`, le préfixe des modules internes, que Syncytium refuse en tête d'un
module d'application (D1029). Il s'écrit donc `_administration`.

Ce que le module enregistre vit en base, dans ses entités :

| Ce qu'il enregistre | Où le lire |
|---|---|
| les comptes, l'entité système `user` (D719) | [les comptes](03-comptes.md#lentité-système-user) |
| l'association de chaque groupe au système d'authentification (D1789) | [l'entrée par les groupes](../07-securite/02-groupes.md#lentrée-par-les-groupes) |
| l'audit : les lectures, les actes privilégiés et leur motif (D704, D1817) | [ce que la sécurité enregistre](../07-securite/08-audit.md) |
| les valeurs surchargées des réglages dynamiques (D588) | [les réglages](#les-réglages) |

## La double garde

Le module est au degré minimal `administrator` (D710). Un degré est le
niveau d'autorisation d'un groupe : `reader`, `user`, `manager` ou
`administrator`. Pour les autres modules, l'affectation d'un
utilisateur suffit à ouvrir le menu. Ici, elle ne suffit pas : le degré
est exigé en plus. C'est la première garde.

La seconde tient à l'accès administrateur lui-même, qui est à double
entrée (D712, D1791) :

- **l'appartenance à un groupe du degré `administrator`** : le groupe
  `administrator`, que le socle fournit d'office, ou un groupe que le
  concepteur déclare à ce degré ;
- **la désignation individuelle de l'utilisateur**, un acte local, fait
  dans le module.

Dans l'entrepôt (le cas 5), un seul groupe porte le degré :

```yaml
# Le groupe de l'administration
administration:
  label: Administration
  description: Le pilotage de l'entrepôt — les migrations, leurs indicateurs, leurs anomalies.

  # Le degré d'autorisation
  # Le seul groupe au degré administrator : il lance les migrations et réinitialise leur couverture.
  degree: administrator
```

Une logisticienne membre du groupe Entra associé à `administration`
n'entre donc pas encore dans le module : il faut qu'un administrateur
l'y désigne nommément. Les groupes et leurs degrés sont au chapitre 7 :
[le groupe administrator](../07-securite/02-groupes.md#le-groupe-administrator).

## Les entrées du menu

Le menu du module est construit et maintenu par Syncytium (D710, D751).
Chaque entrée ouvre une part de l'administration :

| L'entrée | Ce qu'elle porte | Où le lire |
|---|---|---|
| les réglages | les paramètres statiques et dynamiques : la consultation des deux, la surcharge des seuls dynamiques (D711) | [les réglages](#les-réglages) |
| les comptes | les comptes, leurs groupes, leurs modules (D341) | [les comptes](03-comptes.md) |
| les associations de groupes | les propriétés qui relient chaque groupe au système d'authentification (D1788, D1789) | [l'entrée par les groupes](../07-securite/02-groupes.md#lentrée-par-les-groupes) |
| les sessions | les sessions d'un compte, visibles et révocables (D693) | [les sessions](03-comptes.md#les-sessions) |
| l'audit | qui a lu quoi, les actes privilégiés et leur motif (D704) | [ce que la sécurité enregistre](../07-securite/08-audit.md) |
| les tâches | la file, ses contrôles, la relance (D56, D61) | [la supervision des tâches](04-taches.md) |
| les migrations | le module `_migration` : les passages, leurs compteurs, leurs anomalies (D711) | [le module `_migration`](09-migration.md) |
| la télémétrie | le tableau de bord « telemetry » : les usages, la collecte par champ à la demande (D736) | le chapitre 11, [la télémétrie](../../telemetry.md) |
| la santé | l'état de l'instance, en temps réel : l'accueil de l'administrateur (D731, D1452) | [la santé](05-sante.md) |
| la sauvegarde | les archives, le déclenchement (D751) | [la sauvegarde](07-sauvegarde.md) |
| les avis de sécurité | le fichier d'avis lu, sa date, la lecture à la demande (D1445) | [la veille des CVE](05-sante.md#la-veille-des-cve) |

Deux précisions :

- **l'entrée « migrations » est conditionnelle** (D711) : elle n'existe
  que si la version déclare `migrations:`. L'entrepôt la montre ; le
  tiny (le cas 1), qui ne reprend aucune donnée, ne l'a pas ;
- **la liste reste ouverte** : elle s'enrichit avec le socle.

La restauration d'une sauvegarde, elle, n'est pas dans le menu :
l'application à restaurer est peut-être hors d'usage, et le geste vit
hors d'elle (D751). Voir
[la restauration](07-sauvegarde.md#la-restauration).

## Les réglages

> **Un paramètre** est une valeur réglable et nommée, que les
> expressions lisent par `context.settings.<nom>`. Il est statique, ou
> dynamique : surchargeable à chaud par l'administration
> ([glossaire](../../glossaire.md)).

### Statiques et dynamiques

Une valeur peut vivre à trois endroits, qui n'ont pas le même rythme
(D573) :

| La valeur | Où elle vit | Ce qu'il faut pour la changer |
|---|---|---|
| un paramètre statique | dans la configuration | une nouvelle version |
| un paramètre dynamique | dans la configuration pour sa valeur de départ, en base pour sa surcharge | un geste dans le module d'administration |
| une donnée | en base | une saisie, par qui en a le droit |

Le concepteur déclare le mode de chaque paramètre (D588). La forme
longue porte le mode, le type et la valeur de départ ; la forme courte
est un texte statique (D589, D590) :

```yaml
# Le taux de TVA
# Dynamique : l'administrateur le surcharge sans nouvelle version.
taux: { mode: dynamic, type: decimal, value: 20 }

# La marge cible
# La forme courte : un paramètre statique, de type texte.
marge: 10%
```

L'entrée « réglages » montre les deux sortes (D711) :

- **les statiques se consultent** : l'administrateur voit ce que la
  version en service a fixé ;
- **les dynamiques se surchargent** : la valeur saisie remplace la
  valeur de départ, aussitôt, sans republier.

Un administrateur qui lit un taux à 20 et le passe à 19,6 n'a touché à
aucun fichier. À la version suivante, sa surcharge demeure : elle vit en
base, la description ne porte que la valeur de départ.

### Les réglages dynamiques du socle

Le socle a ses propres paramètres dynamiques. L'administrateur les
règle selon la charge et le stockage de son installation :

| Le paramètre | Sa valeur de départ | Ce qu'il règle | Où le lire |
|---|---|---|---|
| `operation.cooldown` | `1min` | le temps de repos d'une opération appelée par l'API (D904) | [ce qui se règle, et où](../09-moteur/08-disponibilite.md#ce-qui-se-règle-et-où) |
| `operation.retention` | `90d` | la durée pendant laquelle le résultat d'une opération reste consultable (D906) | [la file](../06-operations/05-taches.md#la-file) |
| `sandbox.retention` | `7d` | la durée d'inactivité au-delà de laquelle l'instance d'une sandbox est supprimée (D912) | [la sandbox et ses instances](06-environnements.md#la-sandbox-et-ses-instances) |
| `logging.throttle` | `1min` | la fenêtre pendant laquelle un même événement de sécurité est agrégé au journal (D926) | [le throttling](08-journaux.md#le-throttling) |

Les deux premiers se surchargent aussi à la déclaration d'une
opération, par `cooldown:` et `retention:` : la déclaration l'emporte
alors sur le réglage général. Les seuils de la télémétrie sont des
paramètres dynamiques eux aussi (D740) : ils sont au chapitre 11. La
table complète des valeurs par défaut est au chapitre 1 :
[l'inventaire des défauts](../01-configuration/05-defauts.md).

### Ce qui ne se règle pas ici

Tout ne se surcharge pas à chaud. Trois sortes de valeurs échappent au
module, chacune pour une raison :

| Ce qui ne se règle pas ici | Où cela vit | Pourquoi |
|---|---|---|
| le déterminisme d'une opération et sa fenêtre | au contrat du hook (D904, D905) | une opération est déterministe ou non : cela ne change pas sans que son code change |
| les bornes de la session, le verrouillage et l'invitation d'un compte local | aux paramètres du connecteur d'authentification, à l'environnement (D1805) | ils tiennent à la classe du connecteur, qui déclare les siens |
| le niveau du journal | au fichier `logging.yml` de l'environnement (D737) | la journalisation se configure en dur, jamais à chaud |

## Les actes réservés au module

Certains gestes n'existent que dans le module d'administration. Ils ne
se déclarent pas, ne s'appellent pas depuis un écran du concepteur, et
demandent tous le degré `administrator` :

- **l'invalidation d'un résultat gardé** (D60) : voir
  [invalider un résultat gardé](04-taches.md#invalider-un-résultat-gardé) ;
- **la réactivation d'un enregistrement désactivé** (D903). Dans
  Syncytium, supprimer un enregistrement le désactive, sans l'effacer.
  Le faire revenir est un acte exceptionnel :
  - ce n'est pas une opération du socle : elle ne se déclare pas, et
    aucun hook ne la porte ;
  - c'est une fonctionnalité des écrans d'administration ;
  - elle est refusée si un enregistrement actif porte déjà la même clé
    fonctionnelle ;
  - l'enregistrement revient avec son identité : c'est le même ;
- **la purge d'un groupe désactivé** (D747) : voir
  [les affectations](03-comptes.md#les-affectations) ;
- **la fusion de deux comptes** (D722) : voir
  [la fusion de deux comptes](03-comptes.md#la-fusion-de-deux-comptes).

D'autres gestes de l'administrateur sont des opérations du socle. Leurs
fiches sont au chapitre 6, [le catalogue](../06-operations/06-catalogue.md)
(D1757) :

| Les opérations | Ce qu'elles font |
|---|---|
| `renew`, `ban` | les opérations dédiées du module : forcer le changement d'un mot de passe, bannir un compte sans le supprimer (D714) |
| la délégation | agir à la place d'un utilisateur, avec ses droits ; chaque trace porte les deux comptes (D715) |
| `restore`, `migrate`, `reset_coverage`, `rgpd.anonymize` | les opérations au plancher `administrator` (D701, D900) |

## Chaque acte est tracé

Un administrateur peut beaucoup : il passe outre les droits d'action,
il agit à la place d'un autre, il arrête la file. La contrepartie est
une règle sans exception : aucun de ses actes n'est sans trace.

- **l'entité d'audit vit dans le module** (D704) : ses surfaces se
  consultent au degré `administrator` ;
- **un acte privilégié s'y trace avec son motif**, une catégorie et une
  note, que l'entité touchée ait ou non un historique (D62, D1817) ;
- **les affectations sont historisées** : qui a donné quel droit, et
  quand (D719).

La liste des actes privilégiés et le grain de l'audit sont au
chapitre 7 :
[les actes privilégiés](../07-securite/08-audit.md#les-actes-privilégiés).
