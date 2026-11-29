# L'administration et l'exploitation de Syncytium

Ce document rassemble **les actes d'administration et les éléments
d'exploitation consignés** — le neuvième artefact préparatoire de la
documentation (Q58, le domaine 6 — D602), après le
[glossaire](glossaire.md), les [composants](syncytium/04-composants/README.md), les
[hooks](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks), les [types](syncytium/02-modele/05-types.md), les
[connecteurs](syncytium/05-connecteurs/README.md), la [migration](syncytium/08-migration/README.md) et les
[droits](syncytium/07-securite/README.md). Les décisions citées renvoient à la
[conception](conception.md). Il consolide l'acquis épars et porte
les points du chantier ouvert (le sujet 3 — le dernier de la passe
de complétude).

## La doctrine

- **Les actes d'administration vivent en base, jamais dans le
  dépôt** (D341) : la configuration décrit les possibles (les
  groupes, les modules, les settings), l'administration affecte et
  ajuste — les deux mondes ne se mélangent pas ;
- **le degré `administrator`** (D699/D701) garde les gestes : porté
  par le groupe, l'appartenance obligatoire — le plancher que la
  déclaration ne peut abaisser ;
- **le module porté par Syncytium** (le patron D666) : le socle est
  le premier client du mécanisme (D408) — les entités et les
  surfaces d'administration sont des entités et des surfaces
  standard ;
- **expliciter plutôt que subir en silence** : la supervision, les
  alertes et les rapports naissent du modèle — rien ne s'ajoute
  après coup.

## Le module d'administration (D710)

**Un seul module, au degré minimal `administrator`** — le premier
module à plancher : l'affectation ne suffit pas, le degré du groupe
(D699) est exigé — la double garde. **Les entrées sont un menu
construit et maintenu dans Syncytium** :

- **les settings** — les paramètres **statiques et dynamiques**
  (D588/D711) : la consultation des deux, la surcharge des seuls
  dynamiques (le statique se change par une version) ;
- **la gestion des comptes** (D77/D82/D341) ;
- **les sessions** (D693) ;
- **l'audit** (D704) ;
- **les migrations** (D666/D711) — **l'entrée conditionnelle** :
  disponible seulement si `migrations:` est défini dans la
  configuration (D662) ;
- **la télémétrie** — le dashboard « telemetry » (D736) : les
  usages, la collecte par champ à la demande (voir
  [telemetry.md](telemetry.md)) ;
- **la santé** (D731/D751) — le dashboard temps réel, **les
  connecteurs appelés en clair (`unencrypted:`) en évidence**
  (D901) ;
- **le backup** (D727/D751) — les archives, le déclenchement ; **la
  restauration n'est pas un écran** : une commande interne de
  Syncytium (D751 — l'application restaurée est peut-être morte, le
  geste vit hors d'elle) ;
- … (la liste reste ouverte — elle s'enrichit avec le socle).

**Le module exploite les différentes facettes de Syncytium** — le
module (D416), les entités, les menus (D193/D440), les composants
graphiques (D437–D569) : l'administration n'a rien de spécial, elle
est une application Syncytium (le patron D666 généralisé).

## Les actes d'administration consignés

### L'organisation des comptes (D712–D713)

- **le groupe `administrator` par défaut** (D712) : le socle le
  fournit d'office (groups.yml n'a pas à le déclarer) ; **l'accès
  administrateur est à double entrée** — l'appartenance au groupe
  **et** la désignation individuelle de l'utilisateur (l'affectation
  nominative D341) ;
- **la synchronisation selon le mode d'authentification** (D713) :

| le mode | la source des comptes | l'édition dans Syncytium |
|---|---|---|
| `local` | la création et l'affectation **manuelles** par l'administrateur | pleine |
| `azure_ad` | **le groupe Syncytium associé à un ou plusieurs groupes AD** — la classe d'authentification récupère les groupes puis leurs utilisateurs (le contrat `directory` D633 : `get_groups`, `get_users_from_group`) | **lecture seule** (l'annuaire est maître) — sauf les propriétés hors annuaire |
| `sso` | comme le directory | lecture seule — **sans la gestion du mot de passe** |
| `none` (D759) | **l'utilisateur par défaut** — implicite, au groupe par défaut, le degré `administrator` (le domestique) | n/a — aucun compte à gérer |

Les familles `authentication` (D692) et `directory` (D633)
**coopèrent** — comme `file` et `storage` (D636) : l'une authentifie,
l'autre fournit la lecture des groupes et des utilisateurs.
**Keycloak** entre comme une classe de la famille `authentication`
(D716 — le visage concret du volet SSO) ; **le groupe
`administrator` peut être associé à un groupe du directory** (D717 —
la double entrée demeure : la désignation individuelle reste l'acte
local).

### Le mode safe (D718)

*Depuis le 28/11/2026 (D2192)* : quand l'authentification manque, le
bris de glace vient d'abord, dans l'application en service ; le mode
safe ne sert que s'il ne suffit pas, les droits verrouillés ou la
configuration cassée.

**La porte de secours** — quand l'annuaire est injoignable, le SSO
cassé ou les droits verrouillés par erreur : **un mode d'exécution
au lancement** de l'application (jamais atteignable depuis
l'application vivante) — **le module administration seul** (aucune
donnée métier servie), l'accès par **le compte administrateur
principal** et **le mot de passe fixé à l'installation** (le patron
des secrets D707 — hors annuaire, hors configuration versionnée ;
D2163 : c'est **le compte de secours**, un seul pour l'amorçage, le
bris de glace et le mode safe, son mot de passe dans les variables
d'environnement) ;
le mode safe est **tracé** (l'audit D704) — la porte de secours
n'est jamais une porte dérobée. **Le mode safe désactive toutes les
conditions indispensables** (D745 — l'envoi de mails n'est plus un
critère de démarrage : le seul mode exempté de D626) ; et **le refus
de démarrer s'explique toujours** : Syncytium fournit la raison du
non-démarrage (la configuration corrompue, le connecteur
indisponible, la perte du réseau…).

### Le détail de l'utilisateur et du groupe (D719)

```yaml
# l'entité système user — définie, construite et maintenue par
# Syncytium, jamais déclarée par le concepteur
user:
  label: "{first_name} {last_name}"
  fields:
    login:        { type: text, rgpd: personal }      # la clé d'unicité (D82)
    email:        { type: email, rgpd: personal }
    first_name:   { type: text, rgpd: personal }
    last_name:    { type: text, rgpd: personal }
    language:     reference                            # la langue → le fuseau (D217–D225)
    theme:        reference                            # le thème choisi (D753 — parmi les visibles)
    account_type: enum [technical, internal, customer] # la typologie (D77)
    origin:       reference                            # le connecteur d'authentification (D713)
    status:       enum [active, banned, locked]        # ban (D714), le verrouillage
    admin:        boolean                              # la désignation individuelle (D712)
    password:     password                             # le local seul — jamais relu (D463)
    groups:       association with group               # l'affectation en base (D341)
    modules:      association with module              # l'affectation en base (D416)

# groups.yml — la configuration (le déclaré)
groups:
  managers:
    degree: manager                    # D699
    groups: [sales_team, accounting]   # la composition acyclique (D414)
```

**Les régimes** : la fiche synchronisée en **lecture seule** (D713 —
sauf `admin`, `modules`, `status` : les propriétés hors annuaire) ;
l'UUID interne hors déclaration (D142) ; l'entité **historisée**
(qui a donné quel droit, quand), ses lectures à l'audit. **La ligne
de partage** : la configuration déclare la structure (les groupes,
les degrés), la base porte les appartenances et l'association aux
groupes du système d'authentification — saisie dans les propriétés que
le connecteur fournit, le GUID pour Entra (D1788), enregistrées dans le
module `_administration` du méta-modèle (D1789) ; l'écran du groupe
montre les deux faces.

### Le quotidien du compte local (D720–D722)

- **l'invitation** (D720) : le compte naît sans mot de passe — le
  lien à durée limitée, l'utilisateur définit son secret,
  l'administrateur ne le connaît jamais (D463/D703) ; le compte
  n'entre pas tant que l'invitation n'est pas honorée ;
- **le mot de passe oublié** : le lien de réinitialisation à durée
  limitée ; le `renew` (D714) en est le pendant administratif —
  toujours le lien, jamais une valeur ; **indisponible en SSO** (le
  mot de passe n'est pas géré par l'application) ;
- **le verrouillage** — **le volet local seul** : N échecs
  verrouillent (`status: locked`), le déverrouillage par l'attente
  ou l'administrateur ; les échecs tracés (D704) :

```yaml
settings:
  application:
    account:
      lockout:    { mode: dynamic, type: integer,  value: 5 }     # les échecs
      cooldown:   { mode: dynamic, type: duration, value: 15min } # l'attente
      invitation: { mode: dynamic, type: duration, value: 48h }   # la validité des liens
```

- **le changement de mail** (D721) — l'UUID survit (D82) ; deux
  chemins : **l'administrateur** (le changement direct, sans
  vérification — tracé) ou **le profil** (la double validation en
  chaîne : le clic depuis l'ancienne adresse, puis la validation
  depuis la nouvelle) ;
- **la fusion** (D722) — l'opération de l'administrateur : le
  survivant désigné, l'autre **désactivé** (jamais supprimé) ; **la
  perte éventuelle des historiques du compte désactivé est
  assumée** — pas de re-parentage rétroactif des traces.
- **les mails du socle** (D723) : l'invitation, la réinitialisation
  et la validation de changement d'adresse sont **des templates
  `mail` du socle** (D562/D564 — le mustache + markdown, l'envoi par
  le smtp D628, la langue de l'utilisateur D217–D225) ; **Syncytium
  les fournit par défaut, la configuration de l'application peut les
  redéfinir** (D186).

### Les opérations dédiées et la délégation (D714–D715)

Décrites au chapitre 6, [le catalogue des opérations](syncytium/06-operations/06-catalogue.md),
les opérations dédiées du module d'administration comprises (D1757).

### Les comptes et les affectations

- **la typologie des comptes** (D77) : technique (l'API),
  utilisateur interne, client provisionné par l'ADV, client
  auto-créé vérifié — l'étanchéité par canal ;
- **l'identité interne = l'UUID stable** (D82) ; la clé d'unicité
  définie par le connecteur (le GUID Entra + courriel, le login
  local) — **l'opération d'administration de re-liaison/fusion**
  des comptes ;
- **les affectations** utilisateur↔groupes et utilisateur↔modules
  (D341/D414–D416) — en base, par l'administrateur ; le groupe porte
  le degré (D699), **un compte sans groupe est un `reader`** (D1793) ;
- **le provisionnement** : les utilisateurs associés par le
  concepteur ou par la passerelle d'authentification (D418/D692 —
  la famille `authentication`, la synchronisation par le
  `directory` D633) ;
- **les jetons des comptes techniques** (D692) : créés et révoqués
  par l'administration — la classe `local` les vérifie.
- **le compte technique aux groupes** (D746) : l'appartenance
  obligatoire (D699) vaut pour tous les types de comptes —
  l'inviolabilité des informations (D599) ;
- **le groupe absent = désactivé** (D747) : un groupe retiré de la
  configuration se désactive (réversible — la réapparition
  réactive) ; **la purge est une opération d'administration, jamais
  automatique**.

### Les sessions (D693)

Les sessions d'un compte **visibles et coupables** — la révocation
est un acte d'administration ; les réglages (`duration`/`limit`) en
settings dynamiques, ajustables sans republier.

### Les settings dynamiques (D588–D590)

`{ mode: dynamic, type:, value: }` — la valeur par défaut déclarée,
**surchargée via le module d'administration** ; la cascade
application → module → entité.

**Le cooldown des opérations** (D58/D904) en fait partie —
`operation.cooldown` (défaut `1min`), l'API seule : « le cooldown
est un paramètre d'administration et il peut être configurable » ;
la surcharge `cooldown:` à la déclaration de l'opération ; **la
rétention du résultat** de même (D55/D906 — `operation.retention`,
défaut `90d`, la surcharge `retention:`, le résultat échu purgé).
**Le déterminisme, lui, n'est pas un paramètre** : il vit au contrat du
hook avec `execution: once` et la fenêtre (D904–D905) ;
l'administration en porte seulement **l'invalidation
du cache** (D60 — l'opération + ses paramètres, l'opération, tout).

### L'audit (D702–D704)

L'entité d'audit **vit au module d'administration** : le grain à
l'acte (la lecture en masse, la transaction, le nombre d'éléments),
le défaut automatique (`rgpd: sensitive`), `trace: audit`/`limited` ;
les surfaces standard la consultent (le degré `administrator`), la
rétention déclarée (D411).

### Le suivi des migrations (D666–D668, D711)

**L'entrée « migrations » du module d'administration** (`_administration`
— le préfixe des modules internes, D1029 ; D711 —
conditionnelle : `migrations:` défini) : le module `_migration` — les
passages et leur ligne d'exécution (l'état, les horodatages,
l'instantané, les trois jeux de compteurs, les deux indicateurs), la
table des clés d'origine, les versions du modèle lu, les anomalies —
**l'évolution de la qualité dans le temps** : la ligne d'exécution
reste sans délai, le détail des anomalies vit dans le module,
partitionné par date, gardé le temps de `retention:`, sous `mirror:`
(D1889, D1892) ; la vue
par les surfaces standard ; l'administrateur y lance, interrompt et
relance les passages (D1077). Le module — le déroulé d'un passage,
ce qu'il garde, son modèle, ses rapports, ses surfaces — est décrit
dans [migration.md](migration.md) (D1028, D1030–D1080).

### La veille des CVE (D1431, D1444–D1445)

Le bloc `security_advisories:` de l'environnement — `url:`, `every:` —
relie l'instance au fichier d'avis de sécurité que le projet publie
pour son core ; **le module d'administration porte une entrée** (D1445)
qui montre le fichier lu tel quel, la date de la dernière lecture, les
avis de sécurité qui concernent le core et les bibliothèques déclarées
par les hooks, et **un bouton qui exécute la lecture hors de la
fréquence**, un acte d'administration tracé ; **la santé porte le
nombre de CVE à traiter, le mail des faits marquants les CVE de la
période**, quand la veille est active (D1451). La veille elle-même reste
au dépôt du source (D924) ; la mise à jour du core, une migration
technique sur sollicitation (D17).

### Les opérations d'administration du socle (D701)

Les planchers `administrator` : **`restore`** (la restauration par un
changement de référence — le geste inverse de la bascule, D678/D2136),
**`migrate`** (D667), **`rgpd.anonymize`** (D697, D1333) ; les planchers
`manager` : **`import`** (D211/D238), **`report`**, **`rgpd.extract`** (D1331,
D1333). Chaque opération a sa fiche au chapitre 6,
[le catalogue des opérations](syncytium/06-operations/06-catalogue.md) (D1742, D1757).

## L'exploitation consignée

### Les environnements (D339, D342–D343)

`environments/` — un dossier par environnement (staging, production
active, passive) : `environment.yml` + les connecteurs (D617) + les
journaux + les settings + la documentation, **spécifiques à
chacun** ; l'actif/passif du PCA-PRA (D112–D114) — la réplication
différentielle (le mode `relative` de la migration, D649/D671).

*Depuis le 28/11/2026 (D2164–D2168)* : le statut `sandbox` s'efface, et
`versions/sandbox/` avec lui. La sandbox est l'environnement que le
statut `beta` désigne, le staging dans les cas. Une beta nomme son
origine par `from:` et le seul numéro ; au dépôt, Syncytium copie
d'office la base de l'origine, et la migre si une clé de `version.yml`
le demande ; la recharge réinitialise ses données, à la demande de
l'administrateur. Ce qui suit, écrit pour un statut `sandbox`, se relit
ainsi au chapitre 10 ; le chapitre 9 le décrit :
[la sandbox](syncytium/09-moteur/02-ingestion.md#la-sandbox).

**La sandbox** (D907–D908) : « tester et évaluer la description en
cours dans un environnement fermé et sécurisé (tant sur la base de
données que sur les hooks en cours) » — **un statut de `versions/`**
(`sandbox/sandbox.yml`, déclaré à l'usage D804, lié à son
environnement par `environment:` D805) ; **`from: <statut>/<version>`
dans chaque `version.yml`** (D909) nomme l'origine (`beta/v1.0.0.0`,
ou une autre sandbox — les migrations par transitivité) ; à
l'initialisation, **la duplication** de l'origine
(`duplicate_instance` D680 — la base, les fichiers, la
configuration) puis **la migration** jusqu'à la version de la
sandbox ; **les connecteurs de son environnement** (D911 — à la main
du concepteur, le mock comme pour beta), l'origine jamais touchée ;
**la promotion vers `beta` ou `production` par un geste de fichier**
(D910) — **`from:` retiré à la promotion** (sinon une erreur avant
l'ingestion), **l'origine promue casse le lien** des sandboxes qui
la citaient (une erreur — D928) — le staging de D112 qui trouve sa
déclaration. **L'éphémérité
(D912 — « le fonctionnement de docker », la seconde option validée)** :
**l'instance survit à l'arrêt** (relancer ne redéclenche ni
duplication ni migration), **la suppression est un geste** — la
commande de l'administrateur ou **la rétention d'inactivité**
(`sandbox.retention`, `7d` en setting dynamique, l'instance dormante
supprimée d'office, annoncée la veille aux faits marquants D733) ;
**le registre des instances** (l'origine, la taille, le dernier
usage) à la vue de santé (D731). **L'ingestion d'une sandbox est un
acte d'administration** (D921) : le dossier de la version posé ne
fait rien de lui-même — la duplication, la migration et la rotation
des clés (D915) se déclenchent par l'administrateur, au module ou
par la commande, tracées ; quatre gestes en commande :

```bash
syncytium sandbox list                 # les instances — l'origine, la taille, le dernier usage
syncytium sandbox remove v1.0.0.2      # la suppression explicite
syncytium sandbox prune                # les inactives au-delà de sandbox.retention
syncytium sandbox reload v1.0.0.2      # la recharge (D922) — l'ingestion rejouée depuis from:, la déclaration intacte
```

**La recharge** (D922) — « une ingestion limitée à l'usage de la
sandbox » : la duplication, la migration et la rotation (D915)
rejouées, la déclaration intacte ; un acte d'administration (D921),
**réservé au statut `sandbox`** — `beta` et `production` ne se
rechargent pas.

*En proposition depuis le 29/11/2026 (D2208)* : une instance est un
serveur que sert un démarrage de Syncytium. Un poste informatique peut
en porter plusieurs : une par environnement, une par version beta. La
production est ainsi à l'abri d'une beta. Le lancement précise
l'environnement et la version : `latest` désigne la dernière, et une
configuration mise à jour déclenche la migration de version, si elle
est nécessaire ; une beta se lance par sa version, toujours nommée.

### Le lien actif/passif (D724)

**Le passif est dormant** — ni lecture ni service pendant la vie
normale. **Les trois modes de gestion** (l'écriture `replication:`
en proposition, dans `environments/passive.yml`) :

| le mode | la mécanique | le failback |
|---|---|---|
| `disabled` | **le défaut** — pas de passif, pas de synchronisation (D725) | — |
| `brut` | **la copie de l'instance à intervalle régulier** — les fichiers des entités, les fichiers de configuration et la base | non |
| `differential` | **la base au natif du moteur ou de l'infrastructure** (Syncytium ne gère pas la base) ; Syncytium synchronise **les fichiers des entités et de configuration** | non |
| `synchronous` | **les actions historisées, transmises au passif, l'exécution confirmée supprime l'action en attente** (le patron de la file — D686) ; **une translation** (D744) : la sérialisation des enregistrements (D687) expédiée, **les fichiers répliqués de même** (l'upload suivi) | **oui** — le rejeu s'appuie sur la sérialisation réalisée |

**Une montée de version est couverte par les trois modes** : la
copie l'emporte (brut), les fichiers de configuration la portent
(differential), l'action de migration s'expédie comme les autres
(synchronous). **L'invariant** (D744) : les deux instances
actif/passif sont **forcément les mêmes versions de schéma, aux
mêmes configurations** — la réplication ne traduit jamais entre
versions. La bascule reste un acte d'exploitation ; le retard
de synchronisation se surveille (l'alerte D626 au-delà d'un seuil).

**La mise à niveau au chargement (D801)** : au démarrage — et sans
redémarrage ensuite, la configuration se relisant à chaud —
l'application rejoint **la version la plus élevée du statut de son
mode d'exécution** (beta | production) ; la procédure de migration
de schéma (D673–D679) est le bras du geste. « Être en mesure de
monter de version sans avoir besoin de redémarrer l'application »
est un point crucial du projet.

**La déclaration** (D726) — dans `environments/passive.yml` :

```yaml
replication: disabled                  # le défaut (D725) — pas de passif

replication:
  mode: brut                           # la copie entière (D724)
  every: daily[02:00]

replication:
  mode: differential                   # la base au natif ; les fichiers par Syncytium
  every: 15min

replication:
  mode: synchronous                    # le journal d'actions — le flux continu
```

### La sauvegarde et la restauration (D727–D729)

- **la sauvegarde** (D727) : `duplicate_instance` (D680) + les
  fichiers des entités + la configuration, **vers une destination
  précisée** — un zip ou un espace de stockage ; **la rétention en
  jours** (l'archive échue supprimée) :

```yaml
backup:
  destination: zip:/backups/           # ou un connecteur de stockage
  every: daily[01:00]
  retention: 30d
```

- **la restauration** (D728) : **une image à sa propre vie** —
  l'adresse du point d'entrée fournie au geste, l'application
  restaurée devient une application comme les autres (le clonage
  assumé : le staging depuis la production, l'archive consultable) ;
- **les bibliothèques d'applications** (D729) : la sauvegarde en
  **gabarit distribuable** (le « Hello world ! » D337 industrialisé,
  l'écosystème AGPL) — à la restauration, **le wizard
  d'initialisation** demande les paramètres clés (le storage, les
  connecteurs — l'assistant des secrets D707/D708 enchaîné), **ou le
  storage sqlite natif** épargne toute question : l'application
  démarre seule.

### Les secrets au démarrage (D902)

**Le wizard d'initialisation** (D729) demande les secrets et **les
chiffre lui-même** — l'automatisation que D707 flaguait ; et **au
démarrage, une valeur en clair dans le `.env`** pour une variable
référencée par une clé marquée `*` (D944 — l'ex-liste `secrets:` de
D603) **vaut refus de démarrer** : la raison
est donnée avec la commande à exécuter (`syncytium encrypt` — le
patron du diagnostic D745). Le fail-closed jusqu'au fichier de
secrets. **Et le transit** (D919) : au démarrage, Syncytium vérifie
qu'il est servi en HTTPS — le certificat déclaré à l'environnement
(fourni par l'infrastructure, ou le proxy qui termine), **à défaut
l'auto-signé engendré par le wizard** et rangé avec les secrets ;
aucune exemption, la boucle locale comprise ; en clair, le refus de
démarrer expliqué.

### Le redémarrage après un arrêt brutal (D2154)

Après un arrêt que personne n'a demandé — la panne du serveur, la
coupure de son alimentation, le processus interrompu par le système —,
**le redémarrage le signale** à l'administrateur et **vérifie** ce que
l'arrêt a surpris (une tâche en cours de traitement, une transaction
interrompue). Ce qui était en construction est supprimé : **la base
miroir** d'un passage de reprise ; **la nouvelle instance** d'une
migration de version, avant la relance de la migration ; **le dossier
interne** de la version en cours d'ingestion, pour que la relance ne
considère pas une version partielle. Le chapitre 9 le décrit :
[le redémarrage après un arrêt brutal](syncytium/09-moteur/06-demarrage.md#le-redémarrage-après-un-arrêt-brutal).
**Le transit** (D2155, qui amende D919) : le HTTPS est assuré par un
reverse proxy, **partout** ; le moteur ne le porte pas lui-même. Sur
une installation industrielle existante, l'équipe d'administration
l'assure ; sur un poste informatique domestique, Syncytium **l'installe
et le démarre** — une fonctionnalité optionnelle ; l'auto-signé de D919
y sert, à défaut d'un autre certificat. **Les valeurs en clair**
(D2155) : une compétence du projet Syncytium les repère avant le dépôt
et les fait chiffrer ; elle complète le refus de démarrer de D902.

### La rotation des clés (D730)

Trois déclencheurs : **chaque restauration** (l'image nouvelle, la
machine peut-être autre — la clé environnement + machine D603 impose
la naturalisation), **la duplication d'une sandbox** (D915 — « sandbox
est un environnement » : la copie de l'origine est re-chiffrée sous
la clé de la sandbox, la recharge D922 le rejoue) et **la commande** :

```bash
syncytium rotate    # re-chiffre le .env et les champs des types chiffrants
```

**La copie d'un environnement** (D1078–D1080) : la base de l'environnement
source vers celui de la cible — les données et les modules internes
`_migration` et `_assistance` avec elles (D1078, D1387) ; le détail des
anomalies, en fichiers au dossier interne, n'est pas copié (D2164,
D2180, qui amende D1894) : la cible reçoit les statistiques et les
indicateurs. L'option `--with-storage`, qui emportait les fichiers de
détail des migrations, reste retirée (D1893) :

```bash
syncytium copy production staging   # les données, _migration et _assistance
```

— le re-chiffrement en masse au patron de `migrate` (la transaction,
la progression suivie), l'acte tracé. **Et le seul geste qui rehache**
(D916) : toute empreinte porte l'identifiant de son algorithme, le
passage à l'algorithme courant ne se fait que par `rotate` — jamais
en silence à la vérification d'un mot de passe.

### La santé (D731)

La vue d'office du module d'administration — **l'accueil de
l'administrateur** (D1452), **la disponibilité et la charge en
priorité 1** : le processeur, le disque, la congestion (D1453) — puis
**les statuts, les
files d'attente (D686), les sessions actives, les connecteurs** (le
`ping()` D621 — le feu tricolore) — disponible **en dashboard et en
API** (la supervision externe interroge l'API) ; **l'état de santé
du passif intégré** quand la réplication est active (le retard, le
dernier passage, l'alerte au seuil — D626). **L'état est en temps
réel** (D732) : pas de période de rafraîchissement — l'état pousse
(`refresh: live` — D249/D555) ; l'`every:` du `ping()` rythme la
mesure, jamais l'affichage.

**Le mail des faits marquants** (D733/D748) : **les administrateurs
reçoivent**, **une
fois par jour ou à leur convenance** (l'`every:` calendaire D434 —
**chaque administrateur gère ses notifications et ses déclenchements
via son profil**, D748), le
résumé de la période — **les utilisateurs connectés, les
erreurs/warnings (D343), les changements d'état de santé** (la
liste ouverte) — fondé sur le statut de santé et **son évolution au
cours de la journée** ; le template mail du socle (D723),
surchargeable en configuration, l'envoi par le smtp (D628).

### Les journaux (D343)

Par environnement : le staging en **debug/verbose**, la production
active en **info + puits de logs éventuel**, la passive en
**warning** — les formats et les emplacements différents ; les
journaux **dans la langue technique de l'instance**, définie à la
configuration et non modifiable, l'anglais ou le français selon le mode
d'installation (D1460, qui amende D217–D225), ou une langue apportée
par le projet (D1465). **Le journal est le sixième canal
de la télémétrie** (D737) : les six niveaux
(`verbose`/`debug`/`info`/`warning`/`error`/`exception`) dans la
configuration en dur (**`logging.yml`** — le nom harmonisé D750, renommé D830), la
consultation par **le concepteur seul**, en cas de besoin — hors
IHM. **Le journal d'accès reste au proxy** (D925) ; le journal du
moteur porte **les événements de sécurité** à leur niveau — `info`
(l'authentification, la rotation, l'ingestion, la recharge),
`warning` (les échecs, les refus, le secours, le mode safe, le
passe-droit, la délégation), `error` (les connecteurs) — jamais un
secret ; **le throttling des traces** (D926) : la première
occurrence tracée, les suivantes agrégées dans la fenêtre
(`logging.throttle`, `1min` en proposition) — l'événement, le début,
la fin, le nombre.

### La supervision (D621, D625–D627)

- **`ping()`** sur chaque connecteur — les statuts (`error`,
  `initialized`, `disconnected`, `connected`, `closed`…), la
  fréquence à l'`every:` ;
- **la position de sécurité** : l'erreur → la page de maintenance +
  **l'alerte émise** ; l'`onerror` gradué (le mock du connecteur non
  critique, la maintenance du connecteur clé) ;
- **la condition indispensable** (D626) : l'application ne démarre
  que si le mail à l'administrateur est possible — le canal d'alerte
  avant tout.

### Les secrets (D603, D707–D708)

Le `.env` jamais versionné, les clés obligatoirement chiffrées (la
clé dérivée environnement + machine) ; **les commandes** :

```bash
syncytium encrypt DB_PASSWORD "le-mot-de-passe"   # chiffre et enregistre
syncytium decrypt DB_PASSWORD                      # la vérification, le débogage
```

### Le cycle de vie des versions (D338–D340, D332)

Le statut = l'emplacement (`beta/`, `production/`, `deprecated/`,
`forbidden/`) — les transitions par gestes de fichier ; le registre
des versions essayées (le retry par bump du build) ; le délai de
grâce du schéma remplacé (D675/D678).

## La télémétrie (P9 — Q12–Q13 closes depuis juin)

**Q12 est résolue** (D38–D41) : les usages agrégés sur le schéma (le
champ à la volée D38/D46, l'entité stockée D39), les acteurs
identifiés **sur les seuls comptes techniques** (D40 — la gestion
d'intégrations, jamais la surveillance des salariés), les deux
supports (la base + les traces de journal à rétention paramétrable
et option d'anonymisation — D41), le client responsable de
traitement. **Q13 est résolue** (D43–D44) : **les cinq canaux de
restitution** en solution intégrée bâtie sur le méta-modèle — le
tableau de bord des usages (pull), le rapport de dry-run (contextuel
à la migration), la synthèse périodique (push — avec **le volet
conseil** D45 : le cache, la lecture par lot, l'endpoint composite),
l'alerte d'échéance (rare — le Sunset d'API), l'analyse de sécurité
(D43 — les refus journalisés, les seuils D50–D51, la calibration
D97). La détection SEQUITUR (D315–D319) nourrit le conseil.

**La jonction avec l'acquis récent est validée** (D734) — le détail
et les six raccords vivent dans **[telemetry.md](telemetry.md)**
(D735, le dixième artefact).

## Les points ouverts

**Le sujet 3 est soldé** (D743) — et avec lui la passe de complétude
entière (D603–D743) : les domaines 5 et 6 s'ouvrent (les cas d'usage
Q59, la documentation Q58).

## La documentation — la facette de l'administration (D1158–D1159)

*(La rubrique de la matrice de [documentation.md](documentation.md)
§13 ; la colonne 1 — la fonctionnelle — remplie, les autres à leur
rang.)*

**L'administration, dans la fonctionnelle** : le chapitre du socle (§6,
chapitre 2 — ce qui est commun à toute application, borné à ce que la
version emploie) décrit ce que l'utilisateur en touche — le profil (la
langue, la réception des notifications par mail, D1228), le cycle de
vie d'une donnée (la suppression marque sans effacer, D137 ; la
réactivation est l'acte d'un administrateur, D903), les notes de
version. **Les scénarios d'administration** — les migrations, la
sandbox, la rotation des clés, les sauvegardes — relèvent du guide
d'exploitation, non de la fonctionnelle (D1206).

**La documentation est servie et produite par le socle** : dedans, à
ses niveaux (D1138), dans la langue du profil et à la version servie
(D1144) ; la version la plus élevée des actives par défaut (D1123),
les dépréciées renvoyées à leurs notes (D1124) ; l'édition préparée
par un `manager` ou un `administrator` (D1142) ; **la commande**
`syncytium document <environnement> <documentation> [--version]
[--language]` — les neuf par leur clé anglaise (D1167) —, et
`--check`, qui mesure la complétude sans produire (D1221, en
proposition) ; **`notify:`** (D1167 — `release` → les notes et ce qui
change, `beta` → la complétude) ; `visibility:` au projet (D1151).
Le seuil de complétude est à la discrétion du concepteur : le moteur
mesure, ne refuse pas (D1221).

**L'administration, dans le dictionnaire de la donnée** (la colonne 2 —
le rang 2) : **les environnements et les storages n'y sont pas** (D1251
— au guide d'exploitation) ; **le dictionnaire se sert depuis
l'application** (D1123, D1144 — la version et la langue de l'émetteur),
privé par la `visibility:` du projet (D1151), ses données à la demande
(D1216, D1288) ; **l'édition** en est la photographie datée (D1288).
**Les tables de Syncytium** — la version (D680), `user` (D719), le
journal et la table des associations de la reprise (D1037), les
compteurs de télémétrie (D39) — figurent au chapitre 3, signalées
(D1292) ; les données de `_migration` au chapitre 4.1 (D1302). Le
tableau de bord « telemetry » du module d'administration montre les
mêmes chiffres que le chapitre 5.3 (D736, D1288).

**L'administration, dans la réglementation** (la colonne 5 — le rang
3) : **l'entité d'audit** et ses surfaces au degré `administrator`
(D702–D704), le chapitre de la journalisation des accès (D1336) ; **les
dépendances** du moteur et des hooks, calculées à l'instance, au
chapitre de la sécurité (D924, D1337) ; **le nettoyage** reste aux
fichiers et aux traces, l'anonymisation aux enregistrements (D1334) ;
**les tests du RGAA** enregistrés à l'ingestion (D1340) ; le DPO et le
contact déclarés au projet (D1330).

**L'administration, dans le projet et le support** (la colonne 8 — le
rang 4) : **la page des versions** — les statuts par dossier, les dates
d'ingestion et de promotion lues au registre des versions (D1350), les
essais refusés et leur cause (D1357) ; **`syncytium init`** —
l'amorçage qui lit `from:`, récupère le core, ingère, crée l'instance
(D1358, D1360) ; **le profil de l'utilisateur** — ses tickets, l'alerte
régulière `every:` (D1366) ; **la notification** des tickets au groupe
désigné (D1372).

**L'administration, dans la documentation du développeur** (la colonne
3 — le rang 5) : **le compte technique** et sa clé — le mécanisme dit
sans sa valeur, l'administrateur la remet (D1397) ; **l'épinglage de
version** et sa bascule tracée (D98) ; **la console**, ses paramètres
dont l'environnement (D1399) ; les versions servies — la dernière
production et les beta, 200 avec `Deprecation` pour une production
dépassée, 426, 410, 404 (D1418–D1419) ; la trace des envois sortants et
sa rétention au nettoyage (D1422).

**L'administration, dans le D.A.T.** (la colonne 4 — le rang 6) : **les
environnements** — la table, leur nature et leur rôle, les relations
et `syncytium copy` (D1427) ; **`listen:`** et les variables du
déploiement (D1427) ; **le fichier des variables** créé par
`syncytium init` (D1429), les secrets chiffrés (D902) ; **les
journaux** par niveau (D343) ; **la veille des CVE** sur autorisation
de l'administrateur (D1431) ; **la mise à jour du core** sur
sollicitation (D17).

**L'administration, dans le guide d'exploitation** (la colonne 9 — le
rang 7), l'écho d'administration.md pour une instance : **le chapitre
« installer »** et `syncytium init` (D1447, D1450) ; **le fichier des
variables** et leur description (D1429, D1442) ; **les treize fiches de
procédure** sur un plan unique (D1450) ; **la santé en accueil** et sa
priorité — la disponibilité et la charge d'abord (D1452–D1453) ; **le
mail des faits marquants**, les CVE comprises quand la veille est
active (D733, D1451) ; les commandes instanciées avec les noms de
l'instance ; **le mode safe**, le dernier recours (D1459).

**L'administration, dans la maintenance, les risques et les
améliorations** (la colonne 7 — le rang 8) : l'administrateur lit **les
améliorations** (D1492 — à `administrator` ; le concepteur et lui voient
avec les responsables métier) et la part infrastructure, sécurité et
continuité **des risques** (D1490) — la disponibilité et la charge, les
CVE à traiter, le passif, la sauvegarde ; les demandes d'évolution de
`_assistance` par statut (D1370, D1495) ; les seuils de la télémétrie en
paramètres dynamiques (D740) ; aucune notification nouvelle (D1168).

**L'administration, dans la promotionnelle** (la colonne 6 — le rang
9) : la sandbox de démonstration et sa recharge, un geste
d'administration (D921–D922, D1505) ; le module de présentation de
l'outil et le tableau de bord de la santé comme écrans marqués
promotionnels de Syncytium seul (D1509) ; `visibility:` au projet
(D1498).

**Les neuf colonnes sont écrites.**

## Reçu du chapitre 7, pour le chapitre 10 (D1824)

Le recentrage du chapitre 7 sur les privilèges et l'intégrité en fonctionnement
(D1784, D1786) avait envoyé ici ce qui relevait du moteur et de l'exploitation,
déplacé sans réécriture depuis `rights.md` et `security.md`. Le chapitre 9 en a
pris sa part (D2130) : les secrets et le chiffrement, le démarrage d'une
version, le secours, les fusibles, la position de sécurité et les frontières
d'extension sont dans [le fonctionnement du moteur](syncytium/09-moteur/README.md).
Reste, pour le chapitre 10 :

### La disponibilité et la continuité

- **Les environnements** (D112–D114, D616–D617) : la production, les
  stagings éphémères, la passive du PCA/PRA — chacun ses connecteurs
  et ses secrets ; **la sandbox** (D907–D908) : l'évaluation de la
  description en cours et de ses hooks **dans un environnement
  fermé** — un statut de `versions/` dont chaque version nomme son
  origine par `from:` (`beta/v1.0.0.0`, ou une autre sandbox — la
  transitivité), dupliquée à l'initialisation puis migrée ; les
  connecteurs de son environnement (D911 — la fermeture est l'œuvre
  du concepteur, le mock comme pour beta), l'origine jamais
  touchée ; la promotion vers `beta` ou `production` par un geste
  de fichier (D910) — **`from:` retiré à la promotion, sinon une
  erreur avant l'ingestion ; l'origine promue casse le lien des
  sandboxes qui la citaient, une erreur** (D928 — tout lien s'écrit,
  aucun ne se devine) ; **l'instance survit à l'arrêt, la suppression
  est un geste** (D912 — la commande ou la rétention d'inactivité,
  le registre des instances à la vue de santé) ; **son ingestion est
  un acte d'administration** (D921 — le dossier posé ne fait rien,
  l'administrateur déclenche, tracé) ; **la recharge** (D922 —
  l'ingestion rejouée, réservée au statut sandbox) ; la synchronisation porte **la base et les
  fichiers** (D164) ; actif et passif **aux mêmes versions et
  configurations** (D744) ; le retard surveillé, l'alerte au seuil.
- **La sauvegarde** (D727–D729) : l'instance dupliquée + les fichiers
  + la configuration vers une destination, la rétention en jours ;
  **la restauration est une commande hors application** (D751) — une
  image à sa propre vie, la rotation des clés enchaînée.

## Reçu du chapitre 8, pour le chapitre 10 (D2033)

La lecture du chapitre 8 avait envoyé ici ce qui relevait du moteur et de
l'exploitation (D1880, D1881, D1974, D2010), déplacé sans réécriture depuis
`mapping.md`. Le chapitre 9 en a pris sa part (D2130) : le mécanisme de la
migration de version est dans
[la migration de version](syncytium/09-moteur/03-migration.md), l'exécution
d'un passage dans [l'exécution d'un passage](syncytium/09-moteur/04-passage.md)
et [ce qu'un passage laisse](syncytium/09-moteur/05-suivi.md). Reste, pour le
chapitre 10, avec le module `_migration` que décrit
[migration.md](migration.md) :

### Le pilotage d'un passage

- **le module `_migration`** (D666 ; décrit dans
  [migration.md](migration.md) — D1028 : présent dans Syncytium, « ce
  n'est pas aux applications de l'exposer ») — il pilote et supervise
  la reprise : le déroulé d'un passage (le modèle lu, la lecture, les
  cinq phases de contrôle, la comparaison, la bascule), la table des
  clés d'origine, les versions du modèle lu, la ligne d'exécution et
  ses trois jeux de compteurs, les anomalies ; **la vue exploite les
  éléments déjà décrits** : les listes, les kpi, les tableaux de bord
  du catalogue ;
- **le module historisé** (D668, précisé par D1056/D1068) : la ligne
  d'exécution de chaque passage, ses compteurs et ses indicateurs
  restent sans délai de rétention — **l'évolution de la qualité dans
  le temps** (les indicateurs qui montent au fil des ajustements, la
  courbe du catalogue) ; le détail des anomalies vit dans le module
  `_migration`, partitionné par date (D1889).

### Les commandes de `syncytium` (D2098)

Le chapitre 10 reçoit le cadre commun des commandes : aucun n'est posé.
Les commandes ont été décidées une à une, chacune avec son besoin :

| La commande | Ce qu'elle fait | La décision |
|---|---|---|
| `syncytium init` | l'amorçage : le core, l'instance, le fichier des variables d'environnement | D1360, D1429 |
| `syncytium encrypt`, `syncytium decrypt` | chiffrer un secret, le relire | D708 |
| `syncytium rotate` | la rotation des clés | D730 |
| `syncytium copy <source> <cible>` | la copie d'un environnement ; le détail des anomalies n'est pas copié | D1080, D2180 |
| `syncytium sandbox` | la sandbox | D907–D912 |
| `syncytium document <environnement> <documentation>` | l'édition d'une documentation | D1351, D1353 |
| `syncytium language <référence> <souhaitée>` | le catalogue d'une langue à traduire | D1465 |
| `syncytium retro monapp.yml` | la rétro-conception d'une application existante | D2030 |

Il reste à dire, au chapitre 10 :

- la grammaire commune : l'ordre des arguments, la forme des options,
  quand une commande prend un fichier ;
- la liste entière, tenue à un seul endroit ;
- l'installation en une ligne (D1447), à ranger avec elles ;
- le lancement d'une instance : l'environnement et la version, `latest`
  ou une version nommée, obligatoire pour une beta (D2208, en
  proposition).

