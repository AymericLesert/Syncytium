# L'inventaire des défauts du socle

Une configuration ne dit pas tout : ce qu'elle tait, Syncytium le décide
(D1175). Cet inventaire, la suite du
[sous-chapitre 3.5](04-version.md), réunit ces décisions du socle.

Chaque défaut du socle a une propriété, une valeur, un étage, et un
mode, statique ou dynamique. Une valeur dynamique se surcharge aussi par
l'administration, à chaud (D588). Une valeur statique engage le stockage
ou la structure : elle se change par une version. L'inventaire se
complète à chaque défaut nouveau.

Sa structure est celle des settings (D1239) : la propriété se range dans
le bloc de son composant, lui-même rangé dans le bloc de son type de
composant. L'inventaire s'écrit donc comme un `settings.yml` qui
redirait les défauts du socle ; les valeurs sont celles du socle.

```yaml
# Le projet
project:
  # Ce qui se lit sans compte : la page de présentation seule
  visibility: promotional

# La version : sans languages: dans version.yml, la version parle une seule langue, celle du poste informatique
version:
  languages: [<la langue du poste informatique>]

  # Les formats d'écran que la version porte : tous
  screen: [<tous les formats>]

# Le module
module:
  # Le nom d'usage : le nom
  title: "${name}"

  # L'historisation, en cascade vers l'entité
  history: false

  # Le menu : les entités agrégats, les enfants en sous-menu
  menu: <le défaut>

# L'entité
entity:
  # Le nom d'usage et le visage texte : le nom
  title: "${name}"
  label: "${name}"

  # L'historisation
  history: false

  # Les droits : absent, tout est permis, en cascade jusqu'au champ
  allow: <tout permis>

# Le champ : les propriétés communes directement sous field:, puis par type
field:
  # Obligatoire : non, sauf sur l'identité, où c'est implicite
  required: false

  # Le mode : modifiable
  mode: editable

  # Le libellé : le nom
  label: "${name}"

  # L'abréviation : le libellé
  abbreviation: <le libellé>

  # La confidentialité : publique
  confidentiality: public

  # L'audit : les champs sensibles seuls ; audit ou limited en cascade, des settings au champ
  trace: sensitive

  # La recherche : sans searchable:, rien n'est cherchable
  searchable: none

  # La valeur par défaut : nulle ; la valeur n'est pas figée
  default: <nul>
  unmapped: false

  # Le texte : aucune normalisation
  text:
    normalize: <aucune>

  # Le compteur : jamais remis à zéro
  counter:
    reset: never

  # Le montant : la devise est dans la valeur
  amount:
    currency: <la devise dans la valeur>

# L'opération
operation:
  # Le scellé : une relecture avant
  commit: confirm

  # Le délai entre deux exécutions et la rétention des exécutions : dynamiques
  cooldown: 1min
  retention: 90d

  # La notification : tout le monde, dans la zone des notifications de l'application
  notify:
    to: <tout le monde>

# Le groupe
group:
  # Le degré : utilisateur
  degree: user

  # Le persona : généré, nommé par le groupe
  persona: <généré>

# Les surfaces : la surface par défaut, la première déclarée, sinon le défaut du socle
surface:
  default: <la première déclarée>

# Les wizards : le fil d'Ariane en haut
wizard:
  breadcrumb: top

# Les composants graphiques : la taille, tout l'espace
component:
  size: <tout l'espace>

# L'environnement
environment:
  # Le storage : sqlite, implicite au mono-poste
  storage: sqlite

  # La rétention de la version antérieure, après une bascule : sept jours
  retention: 7d

  # Le reverse proxy : celui que Syncytium installe et démarre
  listen:
    proxy: embedded

  # La faible affluence : une semaine d'historique analysée
  low_traffic:
    window: 1w

  # Le dossier des fichiers téléchargés : data/, à la racine du projet, ignoré du git
  data: data/

  # Le dossier interne : volume/, à la racine du projet, ignoré du git
  volume: volume/

  # La documentation : le dépôt, l'édition et l'impression sur demande ; la notification à la promotion
  # d'une version ; la publication selon visibility
  documentation:
    output: <sur demande>
    notify: <à la promotion>
    publish: <selon visibility>

# Le connecteur : les propriétés du socle de tout connecteur, minimales ; une classe en compte d'autres, selon son
# implémentation ; les défauts, en proposition jusqu'à l'implémentation
connector:
  # La connexion : à l'appel
  connection: on_demand

  # Le pool : une connexion
  pool: 1

  # La reprise sur erreur : aucune relance, un délai par famille
  retry: 0
  timeout: <par famille>

  # L'erreur : la page de maintenance pour le storage du modèle, le smtp et l'authentication, le mock pour les autres
  onerror: <maintenance ou mock, selon la famille>

# L'application : les réglages dynamiques
application:
  # La sandbox : sa rétention
  sandbox:
    retention: 7d

  # La journalisation : le throttling des traces
  logging:
    throttle: 1min

  # La télémétrie : les valeurs et leur fréquence au dictionnaire, par la courbe de Pareto
  telemetry:
    values: pareto[80/20]
```

## Le sommaire

- [Les décisions de l'inventaire](#les-décisions-de-linventaire)
- [Le bloc `rgpd:` des settings (D1323)](#le-bloc-rgpd-des-settings-d1323)
- [Le bloc `global_key:` des settings (D2230)](#le-bloc-global_key-des-settings-d2230)
- [Hors de l'inventaire](#hors-de-linventaire)

## Les décisions de l'inventaire

- le projet : `visibility` (D1151) ;
- la version : `languages` (D1101, D1114), `screen` (D1616) ;
- le module : `title` (D1120), `history` (D168, D1174), `menu` (D193,
  D351) ;
- l'entité : `title` (D1120), `label` (D1181), `history` (D168), `allow`
  (D422, D886), `lot_size`, `-1`, tout en une seule fois (D2173) ;
- le champ : `required` (D373, D1170), `mode` (D364), `label` (D1181),
  `abbreviation` (D265, D1619), `confidentiality` (D25), `trace` (D703, D1845), `searchable` (D1308), `default` et `unmapped`
  (D941), `normalize` (D870, D991), `reset` (D409, D410), `currency`
  (D993) ;
- l'opération : `commit` (D596), `cooldown` (D904), `retention` (D906),
  `notify` (D1228) ;
- le groupe : `degree` (D699, D900), `persona` (D1200) ;
- les surfaces : `default` (D186, D438), `breadcrumb` (D549), `size`
  (D533, D549) ;
- la version, sous `beta` : `from`, la dernière version en production (D2177) ; `migrate`, `true`, la copie
  de l'origine est migrée (D2171) ;
- l'environnement : `storage` (D1114), `retention` (D2137), `listen.proxy` (D2171), `data` et `volume` (D2174), `documentation`
  (D1167) ; `low_traffic.window`, `1w` (D2179) ; sans `delay` ni `connections`, le moteur les calcule
  d'après l'historique (D2164, D2169) ;
- le connecteur : `connection` (D621), `pool` (D622), `retry` et `timeout`
  (D625), `onerror` (D627) — confirmés D1712, les défauts en proposition ;
- l'application : `sandbox.retention` (D912), `logging.throttle` (D926),
  `telemetry.values` (D1290, D1291) ; `api.*`, la clé d'API, sa rotation,
  le rate limiting, en proposition (D1801, D1805).

Les valeurs dynamiques sont `cooldown`, la `retention` de l'opération, `sandbox.retention`,
`logging.throttle` et `telemetry.values` ; toutes les autres sont
statiques.

## Le bloc `rgpd:` des settings (D1323)

Le bloc `rgpd:` est à la racine des settings. Il porte les défauts
réglementaires de tout traitement du projet ; ses cinq clés, ses quatre
niveaux et le registre qui le lit sont au chapitre 7 (D1809).

```yaml
# Le réglementaire : les défauts de tout traitement du projet
rgpd:
  # Qui répond des traitements : un groupe
  controller: direction

  # La base légale, une valeur fermée, et la finalité
  legal: contract
  purpose: La gestion des commandes

  # Le contact et le délégué à la protection des données, au projet
  contact: rgpd@entreprise.example
  dpo:
    name: …
    email: …
    phone: …
```

Ces défauts se surchargent par les settings du module, de l'entité, puis
par le traitement, propriété par propriété : quatre niveaux (D1322,
D1324–D1325) ; le contact et le DPO sont au projet (D1330). Ils n'ont pas
de défaut du socle : absent, le registre des traitements écrit « non
précisé ».

## Le bloc `global_key:` des settings (D2230)

Le bloc `global_key:` est à la racine des settings, comme les blocs des
types de champs. Il règle la recherche générale par deux clés (D2229,
D2231) :

- **`similarity:`** pose le seuil de toutes les recherches sur les
  descriptions, celles des entités, des champs et des opérations. Par
  défaut, `0.8` ;
- **`searchable:`** dit le type de comparaison d'une clé écrite en
  forme courte. Par défaut, `strict`.

La recherche elle-même est au chapitre 2 :
[la recherche générale](../02-modele/02-entite.md#la-recherche-générale).

```yaml
# La recherche générale
# Le seuil de similarité des recherches sur les descriptions, et la comparaison d'une clé en forme courte.
global_key: { similarity: 0.8, searchable: strict }
```

Le bloc porte le même nom que la propriété `global_key:` d'une entité :
il en précise les valeurs.

Ces deux valeurs se surchargent par la cascade des settings : la
version, le module, puis l'entité ; le plus proche l'emporte (D359,
D2232). Pour le seul module des tiers, une similarité plus stricte et
une comparaison aux accents près s'écrivent dans les settings du
module :

```yaml
# La recherche générale dans le module
# Une similarité plus stricte, et des formes courtes comparées aux accents près.
global_key: { similarity: 0.9, searchable: normalized }
```

## Hors de l'inventaire

Trois choses ressemblent à des défauts et n'en sont pas :

- le seuil de complétude n'a pas de défaut : le moteur mesure et ne
  refuse pas (D1221) ;
- un projet peut ne déclarer que le statut `production`, sans `beta`
  (D1115) : c'est une règle, non un défaut ;
- les profils de confidentialité (D885) ne sont pas des settings : ils
  vivent à la racine du projet, dans `syncytium.yml` (D1536).
