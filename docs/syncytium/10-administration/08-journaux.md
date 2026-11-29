# Les journaux et le nettoyage

> **Le journal** est le fichier où le moteur écrit, au fil de l'eau,
> ce qui se passe dans l'instance : ses démarrages, ses erreurs, les
> événements de sécurité. Il y en a un par environnement
> ([glossaire](../../glossaire.md)).

Quand une application se comporte mal, on veut savoir ce qui s'est
passé : c'est le journal qui le dit. Encore faut-il qu'il existe au bon
niveau de détail, qu'il ne révèle rien de ce qu'il ne doit pas, et
qu'il ne finisse pas par remplir le disque. Une instance accumule
d'ailleurs bien d'autres choses que ses journaux : le détail de ses
reprises, les résultats de ses opérations, ses archives. Tout cela se
garde un temps, puis se supprime. Ce fichier décrit donc le journal,
qui le lit, ce qu'il porte et ce qui le protège de la saturation ; puis
le nettoyage des fichiers, et, en une table, toutes les durées de garde
d'une instance. Les décisions citées entre parenthèses renvoient au
[registre](../../conception.md).

## Le sommaire

- [Un journal par environnement](#un-journal-par-environnement)
  - [Le fichier `logging.yml`](#le-fichier-loggingyml)
  - [Les six niveaux](#les-six-niveaux)
  - [La langue du journal](#la-langue-du-journal)
- [Qui lit le journal](#qui-lit-le-journal)
- [Ce que le journal porte](#ce-que-le-journal-porte)
  - [Les événements de sécurité](#les-événements-de-sécurité)
  - [Ce qu'il ne porte jamais](#ce-quil-ne-porte-jamais)
  - [Le journal d'accès](#le-journal-daccès)
- [Le throttling](#le-throttling)
- [Le nettoyage des fichiers](#le-nettoyage-des-fichiers)
- [Les durées de garde, en une table](#les-durées-de-garde-en-une-table)
- [La profondeur de l'historique](#la-profondeur-de-lhistorique)

## Un journal par environnement

### Le fichier `logging.yml`

La journalisation se déclare à l'environnement, par la clé `logging:`,
qui nomme un fichier (D343, D830). Celui de la production de
l'entrepôt (le cas 5) :

```yaml
# Le niveau des traces
# Du plus bavard au plus sobre : verbose, debug, info, warning, error, exception.
level: info

# La sortie du journal
# Un fichier par jour, au nom du projet et de la date.
output: file:${SYNCYTIUM_LOG_DIRECTORY}/${...name}-${now:yyyy-mm-dd}.log

# La taille d'un fichier
# Au-delà, le fichier tourne : le suivant prend la suite.
max_size: 128MB

# Le nombre de fichiers tournés
backups: 10
```

La journalisation tient à l'essentiel (D800) : un fichier texte, et la
maîtrise de trois choses.

| Ce qui se maîtrise | La clé |
|---|---|
| le niveau de détail | `level:` |
| les dimensions : la taille d'un fichier, le nombre de fichiers tournés | `max_size:`, `backups:` |
| la durée de garde | une règle du nettoyage : voir [le nettoyage des fichiers](#le-nettoyage-des-fichiers) |

Le niveau se configure dans ce fichier, en dur : il ne se change pas à
chaud, depuis le module d'administration (D737). Un environnement qui
ne déclare pas `logging:` écrit sur la sortie standard, au niveau le
plus bavard, et n'a rien à nettoyer (D1114) : c'est le cas du tiny (le
cas 1).

### Les six niveaux

Du plus bavard au plus sobre : `verbose`, `debug`, `info`, `warning`,
`error`, `exception` (D737). Chaque environnement choisit le sien,
selon son rôle (D343) :

| L'environnement | Son niveau | Pourquoi |
|---|---|---|
| le staging | `debug` ou `verbose` | on y met au point : tout se trace |
| la production active | `info` | le quotidien, sans bruit |
| l'instance passive | `warning` | elle dort : seul l'anormal compte |

Dans l'entrepôt, la production est en `info`, et le staging en
`debug`. Le format et l'emplacement peuvent aussi différer d'un
environnement à l'autre.

### La langue du journal

Le journal est écrit dans la langue technique de l'instance : celle
des traces et du catalogue des erreurs techniques (D1460). Elle se
fixe à la configuration, par `language:` dans `syncytium.yml`, et ne
change plus. L'entrepôt écrit `language: fr` : une petite entreprise
française lit ses journaux en français. La langue technique est l'une
de celles que le moteur porte, ou une langue que le projet apporte
(D1465).

## Qui lit le journal

Le journal ne se lit pas dans l'application : aucun écran ne le
montre. Il se lit sur la machine, en cas de besoin, par celui qui en a
la charge technique, le concepteur (D737).

Un environnement peut aussi envoyer ses traces vers un outil externe,
un puits de journaux, où une équipe d'exploitation les suit avec celles
de ses autres serveurs (D343, D1454). C'est une ouverture vers
l'extérieur : elle paraît au dossier d'architecture technique, et le
guide d'exploitation dit comment la régler.

Le journal ne se confond pas avec l'audit :

| | Le journal | L'audit |
|---|---|---|
| ce que c'est | un fichier, sur la machine | une entité, en base, dans le module d'administration |
| qui le lit | le concepteur, hors de l'application | l'administrateur, dans l'application |
| ce qu'il sert | comprendre un incident | savoir qui a lu ou fait quoi |

Un même événement peut aller aux deux (D925). L'audit est au
chapitre 7 : [ce que la sécurité enregistre](../07-securite/08-audit.md).

## Ce que le journal porte

### Les événements de sécurité

Le journal du moteur porte les événements de sécurité, chacun à son
niveau (D925) :

| Le niveau | Les événements |
|---|---|
| `info` | une authentification réussie, une déconnexion, la révocation d'une session, la rotation des clés, l'ingestion d'une version, la recharge d'une sandbox |
| `warning` | un échec d'authentification, un verrouillage, un refus d'autorisation, un appel refusé pour temps de repos ou pour dépassement de la limite, l'activation du compte de secours, le mode safe, un passe-droit, une délégation |
| `error` | l'erreur d'un connecteur, le passage en page de maintenance |

Chaque ligne dit le compte, l'origine, la ressource ou l'opération, et
la règle ou le motif en cause.

### Ce qu'il ne porte jamais

Une ligne de journal ne contient jamais (D925, D944) :

- un secret, ni la valeur d'une clé marquée `*` dans la configuration ;
- un mot de passe, même erroné ;
- une valeur exclue de toute trace par `trace: limited`, ni une valeur
  de confidentialité `private`.

Un journal copié pour un diagnostic ne livre donc aucun accès.

### Le journal d'accès

Le journal d'accès, une ligne par requête reçue, n'est pas tenu par le
moteur : il reste au reverse proxy, qui voit chaque requête en premier
(D925). Le moteur ne le double pas, même au niveau `verbose`. Le
reverse proxy est décrit au chapitre 9 :
[le chiffrement en transit](../09-moteur/07-secrets.md#le-chiffrement-en-transit).

## Le throttling

Un journal peut devenir une cible : mille échecs de connexion par
minute, et le disque se remplit. Le moteur s'en protège par un
throttling, une agrégation des traces répétées. Il s'applique à chaque
événement de sécurité (D926) :

- **la première occurrence est tracée en entier**, aussitôt ;
- **les suivantes sont comptées**, pendant une fenêtre ;
- **une seule ligne les résume** : l'événement, la date de début, la
  date de fin, le nombre de fois.

Une attaque qui répète mille fois le même échec laisse ainsi deux
lignes, et non mille. Le compte agrégé n'est pas perdu : il nourrit la
détection des usages anormaux, au chapitre 11.

La fenêtre est un réglage dynamique, `logging.throttle`, d'une minute
par défaut : l'administrateur l'ajuste depuis
[les réglages](02-module.md#les-réglages-dynamiques-du-socle).

## Le nettoyage des fichiers

> **La rétention des fichiers** réunit les règles qui suppriment, dans
> un dossier, les fichiers d'un motif au-delà d'une durée ou d'un
> nombre ([glossaire](../../glossaire.md)).

Les fichiers qu'une instance accumule se nettoient par des règles,
toutes de la même forme (D1070). L'environnement les réunit dans un
fichier, que la clé `cleanup:` nomme (D1073). Celui de la production de
l'entrepôt :

```yaml
# Les règles de nettoyage de l'environnement. Chaque règle porte le délai entre deux passages (interval), le dossier
# nettoyé (directory), les fichiers visés (pattern — le groupe date lit dans le nom la date que la rétention compare) et
# la rétention (retention — une durée, ou un nombre sans unité : les n derniers fichiers).

# Le nettoyage du journal
# Les fichiers datés du journal, tournés compris, gardés trente jours.
journal:
  interval: 1d
  directory: ${SYNCYTIUM_LOG_DIRECTORY}
  pattern: '^.*-(?<date>[0-9]{4}-[0-9]{2}-[0-9]{2})\.log(\.[0-9]+)?$'
  retention: 30d
```

Chaque règle est nommée par sa clé, ici `journal:`, et porte quatre
propriétés (D1071, D1074, D1076) :

| La propriété | Ce qu'elle dit |
|---|---|
| `interval:` | le délai entre deux passages du nettoyage |
| `directory:` | le dossier nettoyé |
| `pattern:` | les fichiers visés ; le groupe nommé `date` lit, dans le nom du fichier, la date que la rétention compare |
| `retention:` | ce qui se garde : une durée, `30d`, ou un nombre sans unité, les n derniers fichiers |

Avec cette règle, le journal du 1ᵉʳ mars est supprimé le 31 mars.

Le journal n'est pas le seul client de ce mécanisme : les dossiers
qu'un connecteur surveille pour y prendre des fichiers ont leur règle
de la même façon (D1070). Le nettoyage reste aux fichiers et aux
traces ; les enregistrements, eux, relèvent de l'anonymisation, au
chapitre 7 (D1810). L'écriture du fichier est au chapitre 1 :
[les clés d'un environnement](../01-configuration/03-arbre.md#les-clés-dun-environnement).

## Les durées de garde, en une table

Une instance garde bien des choses, chacune sa durée. Les voici
réunies, avec la clé qui règle chacune :

| Ce qui se garde | La clé | Sans la clé | Qui supprime | Où le lire |
|---|---|---|---|---|
| les fichiers du journal | une règle de `cleanup.yml` | rien n'est supprimé | le nettoyage, à chaque `interval:` | [plus haut](#le-nettoyage-des-fichiers) |
| le détail des anomalies d'un passage de reprise | `retention:`, sous `mirror:`, à l'environnement | quatre-vingt-dix jours | le moteur, à chaque début de journée (D1894) | [le détail et sa rétention](../09-moteur/05-suivi.md#le-détail-et-sa-rétention) |
| le résultat d'une opération | `operation.retention`, un réglage dynamique ; `retention:` à l'opération | quatre-vingt-dix jours | le moteur : le résultat échu est purgé (D906) | [la file](../06-operations/05-taches.md#la-file) |
| la version antérieure, après une migration de version | `retention:`, à l'environnement | sept jours | le moteur, au terme (D2137) | [la rétention de la version antérieure](../09-moteur/03-migration.md#la-rétention-de-la-version-antérieure) |
| l'instance d'une sandbox restée inactive | `sandbox.retention`, un réglage dynamique | sept jours | le moteur, après l'avoir annoncé (D912) | [la sandbox et ses instances](06-environnements.md#la-sandbox-et-ses-instances) |
| les archives de sauvegarde | `retention:`, sous `backup:` | — | le moteur : l'archive échue est supprimée (D727) | [la sauvegarde](07-sauvegarde.md#la-déclaration) |
| l'historique d'une entité | `history:`, sur l'entité | rien n'est historisé | le moteur, au-delà de la profondeur (D1811) | [plus bas](#la-profondeur-de-lhistorique) |
| une donnée personnelle | la règle d'anonymisation de l'entité | — | l'anonymisation, à son échéance | [le réglementaire](../07-securite/07-rgpd.md) |

Deux choses, à l'inverse, se gardent sans limite de durée : la ligne
d'exécution de chaque passage, avec ses compteurs et ses indicateurs,
et la table des clés d'origine, qui vit autant que la migration
(D1068).

## La profondeur de l'historique

L'historisation est la mémoire d'une entité : chaque modification en
photographie l'état. Le concepteur en règle la profondeur, par
`history:` (D411) :

| L'écriture | Ce qui se garde |
|---|---|
| `history: perpetual` | tout, depuis la création |
| `history: temporal[365]` | les trois cent soixante-cinq derniers jours |
| `history: update[10]` | les dix dernières modifications |
| `history: false` | rien |

Déclarer la profondeur est l'affaire du modèle, au chapitre 2. La
tenir est l'affaire de l'exploitation (D1811) : tout ce qui est
antérieur à la profondeur déclarée est supprimé.

Prenons une entité déclarée `history: temporal[365]`. Une fiche y est
modifiée le 1ᵉʳ mars 2026. Le 2 mars 2027, l'état photographié ce
jour-là a plus d'un an : il est supprimé de l'historique. La fiche,
elle, n'est pas touchée.
