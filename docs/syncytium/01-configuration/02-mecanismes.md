# 2. Les mécanismes transverses

Onze mécanismes reviennent dans toute la configuration, quel que soit le
fichier. Ils sont décrits ici une fois. Les chapitres suivants les
emploient sans les redire.

## Le sommaire

- [2.1 La référence de fichier — `~{<fichier>}` (D956)](#21-la-référence-de-fichier--fichier-d956)
- [2.2 Le pattern — la liste par expression régulière (D806)](#22-le-pattern--la-liste-par-expression-régulière-d806)
- [2.3 Le cumul de fichiers sous une carte (D968)](#23-le-cumul-de-fichiers-sous-une-carte-d968)
- [2.4 Les variables — `${…}` (D321)](#24-les-variables---d321)
  - [Rien hors de la configuration (D1440)](#rien-hors-de-la-configuration-d1440)
- [2.5 La marque `*` — la clé confidentielle (D944)](#25-la-marque---la-clé-confidentielle-d944)
- [2.6 L'adressage logique — le point (D363)](#26-ladressage-logique--le-point-d363)
- [2.7 Le langage d'expression dans les valeurs (D90–D92)](#27-le-langage-dexpression-dans-les-valeurs-d90d92)
- [2.8 La forme courte et le bloc (D356)](#28-la-forme-courte-et-le-bloc-d356)
  - [Les groupes de champs (D1273, D1279–D1280)](#les-groupes-de-champs-d1273-d1279d1280)
- [2.9 Les deux formes d'une collection — la liste et la substitution (D1113)](#29-les-deux-formes-dune-collection--la-liste-et-la-substitution-d1113)
- [2.10 Les défauts du poste informatique (D1114)](#210-les-défauts-du-poste-informatique-d1114)
- [2.11 La liste à un seul élément (D2085)](#211-la-liste-à-un-seul-élément-d2085)

## 2.1 La référence de fichier — `~{<fichier>}` (D956)

Dès qu'une configuration se découpe en fichiers, une valeur peut
désigner un fichier plutôt que de porter son contenu. Elle s'écrit alors
`~{…}`. À l'ingestion, cette partie de la configuration est remplacée
par le contenu du fichier, que la configuration charge elle-même.

```yaml
# Les champs de l'entité : le contenu du fichier remplace la valeur
fields: ~{fields.yml}

# Les entités du module : dans une liste, un élément par fichier
entities:
  - ~{article/article.yml}
  - ~{fabrique/fabrique.yml}
```

Une valeur nue est un littéral. Un nom de fichier écrit sans la marque
n'est pas chargé : c'est une erreur d'ingestion, qui refuse la version
([les règles](06-regles.md)). Quatre règles accompagnent la marque :

- **le chemin est relatif au fichier courant** (D768) : chaque fichier se
  lit seul et se déplace avec son sous-arbre ;
- **le contenu ou la référence, partout** (D767, D352) : toute propriété
  accepte l'un ou l'autre, le fichier unique pour le cas simple,
  l'éclatement pour l'entité conséquente. Le découpage en fichiers est
  une préconisation pour les gros projets ; pour un petit projet, un
  fichier court peut suffire (D1999) ; le nommage et l'organisation
  sont libres (D807), le fichier qui porte le nom de son dossier est une
  convention des exemples, pas une règle ;
- **un nom de fichier chargé à l'usage reste nu** : les fichiers de
  données d'un connecteur, les journaux de `logging.yml` ne sont pas de
  la configuration, la marque ne s'y applique pas (D819, D828) ;
- **jamais en collection de flux** : l'accolade casse YAML, `[ ~{a.yml} ]`
  est une erreur ; on écrit la liste en bloc, ou entre guillemets
  simples (D892).

## 2.2 Le pattern — la liste par expression régulière (D806)

Partout où une liste de fichiers se déclare, une expression régulière
peut remplacer l'énumération. Le pattern est une déclaration : il dit le
standard de nommage que le concepteur se fixe.

```yaml
# Les versions du statut : toutes celles dont le dossier porte un numéro en quatre nombres
versions:
  - ~{v[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+/version\.yml}

# Les règles de migration, dans l'ordre de leur préfixe numérique
mapping:
  - ~{mapping/[0-9]+_.*\.yml}
```

L'ordre au sein d'un pattern est alphabétique (D665). Un préfixe
numérique ordonne donc les étapes : `001_…`, `002_…`.

## 2.3 Le cumul de fichiers sous une carte (D968)

Plusieurs éléments partagent parfois les mêmes clés, comme les règles de
migration d'un même article. Pour ne les écrire qu'une fois, une
propriété qui porte une carte, `fields:`, `values:`, `parameters:`,
peut recevoir une liste de références en bloc. Les fichiers se fondent alors en une seule carte.

```yaml
# Les champs d'une règle de migration : deux fichiers partagés, puis les champs propres à la règle
fields:
  - ~{articles/commun.yml}
  - ~{articles/nomenclature.yml}
  - actif: ARCTBLOCAG = ""
    date_creation: ARCJCRE
```

- **la fusion suit l'ordre** : la carte est l'union des clés ;
- **la même clé deux fois est une surcharge** : le dernier l'emporte, et
  l'ingestion lève une alerte ;
- **le pattern y vaut** : `- ~{articles/.*\.yml}`, dans l'ordre
  alphabétique ;
- **un élément est une référence ou une carte en ligne**, fusionnée comme
  le contenu d'un fichier.

Le premier usage est dans l'entrepôt (le cas 5) : les règles de
migration de l'article partagent un bloc de trente-huit champs par
`fields: ~{articles/fields.yml}` (D967), comme une entité le fait depuis
D767.

## 2.4 Les variables — `${…}` (D321)

Ce qui change d'un déploiement à l'autre, ou se répète d'un fichier à
l'autre, ne s'écrit pas en dur : une variable le porte. Elle s'écrit
`${KEY}`, ou `${KEY?défaut}` quand la clé peut manquer, et `KEY` est
l'une de quatre choses.

- **Une variable d'environnement** : `${ENTREPOT_HOST}`,
  `${SYNCYTIUM_LOG_DIRECTORY}`. Sa valeur vient du déploiement.
- **Un mot-clé** : `${PROJECT}`, `${VERSION}`, la liste est extensible.
  `${now:yyyy-mm-dd}` donne l'instant de l'usage, évalué à la demande et
  jamais au chargement, avec un masque dans la notation des types
  (D1069) : le fichier du journal porte ainsi la date du jour.
- **Un élément de la configuration**, en navigation relative remontante :
  `${name}` au même niveau, `${.name}` au niveau précédent, `${..name}` au
  parent du précédent. Chaque point remonte d'un niveau de la structure
  YAML, jamais d'un fichier : un fichier inclus par `~{…}` prend la place
  de sa clé (D1089).
- **Une imbrication** : `${triggers.${environment.name}.filename}`.

L'entrepôt nomme ainsi le fichier de son journal, à la racine de
`logging.yml` (D1092) :

```yaml
# La sortie du journal
# Un fichier par jour, au nom du projet et de la date.
output: file:${SYNCYTIUM_LOG_DIRECTORY}/${...name}-${now:yyyy-mm-dd}.log
```

`${...name}` remonte de trois niveaux. Depuis `output:`, un point mène
aux clés de l'environnement `production`, deux à la carte des
environnements, trois à la racine du projet, où `name:` vaut `entrepot`.
Trois fichiers séparent pourtant cette ligne de `syncytium.yml` :
chacun a pris la place de sa clé. La date, elle, est celle de l'usage.

Un profil de confidentialité, nommé une fois dans `syncytium.yml`, ne
s'interpole pas : le champ le cite par son nom, `confidentiality:
financier` (D1798 ; [03-arbre.md](03-arbre.md) §3.1).

### Rien hors de la configuration (D1440)

Tout ce dont le moteur ou un hook a besoin est dans la configuration, et
nulle part ailleurs. Les variables d'environnement y sont donc toutes
présentes, par construction. La règle vaut pour le développement d'un
hook comme pour celui de Syncytium : un élément de configuration
nécessaire au fonctionnement se trouve dans le fichier de configuration,
jamais à côté. Deux conséquences :

- le fichier des variables que `syncytium init` crée est complet par
  construction (D1429) ;
- le D.A.T. en expose la liste entière
  ([documentation.md](../../documentation.md) §28).

## 2.5 La marque `*` — la clé confidentielle (D944)

Un mot de passe se déclare dans la configuration comme le reste, mais sa
valeur ne doit pas se lire. Une clé suffixée `*` le dit : elle porte une
information confidentielle.

```yaml
# Les paramètres du connecteur
# Le mot de passe porte la marque * : sa valeur est confidentielle, sa variable est chiffrée.
parameters:
  user: ${ENTREPOT_USER}
  password*: ${ENTREPOT_PASSWORD}
```

La marque a trois effets :

- la valeur n'est jamais lisible dans les journaux (D703) ;
- la variable est chiffrée par le wizard d'initialisation ;
- en clair dans le `.env`, elle empêche le démarrage (D902).

C'est la seule forme du secret. Il n'existe pas de liste `secrets:`. Dans
la documentation générée, la clé `*` est la seule chose que le
dictionnaire de la donnée et sa configuration dépliée ne montrent pas ;
tout le reste y est, avec son niveau de confidentialité (D1247).

## 2.6 L'adressage logique — le point (D363)

Un élément s'adresse par son chemin logique, `<module>.<entité>.<champ>`,
avec le point, jamais la barre oblique. Le chemin logique est découplé de
l'arborescence physique : les dossiers sont une convention, les listes de
fichiers disent ce qui est inclus.

- Dans le même module, le nom local suffit : `article` plutôt que
  `technique.article`.
- `name:` porte l'espace de noms (D344, D396) : un doublon de nom est une
  erreur d'ingestion.

## 2.7 Le langage d'expression dans les valeurs (D90–D92)

Un seul langage sert partout où une valeur se calcule ou se vérifie (D90). Il est décrit
dans [le langage d'expression](../03-langage/README.md) : son écriture, ses collections, ses
fonctions. Ce chapitre garde ce qui n'est pas une expression : l'interpolation `${…}`,
résolue au chargement — sauf `now`, évalué à l'usage (§ 2.4) —, et la référence de fichier
`~{…}` (D1583).

## 2.8 La forme courte et le bloc (D356)

Un champ qui n'a que son type s'écrit en une ligne ; le bloc ne vient
que lorsqu'il faut en dire plus. `fields:` est en effet une carte
ordonnée : le nom du champ est la clé, et l'ordre de déclaration est
l'ordre d'affichage par défaut. Une valeur chaîne est le type, tout le
reste étant au défaut. Le bloc sert dès qu'une facette s'écrit.

```yaml
# Les champs de l'entité
fields:
  # Les notes : la forme courte, le type seul, tout au défaut
  notes: text

  # Le code : le bloc, le type et ses facettes
  code:
    type: text[..18]
    required: true
    label: { fr: Code article }

  # La date de création : un type dérivé, déclaré aux settings, en forme courte
  date_creation: date_pmi
```

### Les groupes de champs (D1273, D1279–D1280)

Dans la même carte, une clé qui porte `fields:` sans `type:` est un
groupe (D1289). Il a son `title:` par langue, et ses champs en place ou
dans un fichier référencé.

```yaml
# Les champs de l'article
fields:
  # Le code, hors groupe : le groupe implicite, l'en-tête de l'écran
  code: text[..18]

  # Les prix : un groupe, son titre et ses champs dans un fichier
  prix:
    title: Les prix
    fields: ~{prix.yml}
```

- les champs hors groupe forment le groupe implicite ;
- les noms de champs restent uniques dans l'entité et s'adressent sans le
  groupe ;
- un groupe ne s'emboîte pas ;
- un champ qui porte `type:` et `fields:` n'est pas un groupe : c'est une
  liste de valeurs composées (D115).

## 2.9 Les deux formes d'une collection — la liste et la substitution (D1113)

Les collections `versions`, `modules` et `entities` s'écrivent de deux
manières. Le modèle décrit est le même.

**La liste de valeurs.** Le niveau est nommé, et chaque élément porte son
identifiant dans une propriété : `version:` pour une version, `name:`
pour un module ou une entité. C'est la forme des cas 2 à 5.

```yaml
# Les versions, en liste : chaque élément porte son identifiant dans une propriété
versions:
  - version: 1.0.0.0
    modules:
      - name: annuaire
        entities:
          - name: personne
            fields:
              nom: text[..40]
```

**La substitution.** Le niveau disparaît, et l'identifiant devient la
clé : `1.0.0.0:` remplace `- version: 1.0.0.0`, `annuaire:` remplace
`- name: annuaire`. C'est la forme du tiny (le cas 1), la plus courte.

```yaml
# La même version, en substitution : l'identifiant est la clé, le niveau n'est plus nommé
1.0.0.0:
  annuaire:
    personne:
      fields:
        nom: text[..40]
```

Les deux formes se valent à l'ingestion. Un fichier se lit, se compare et
se documente de la même façon, quelle que soit l'écriture. Dans la
substitution, le moteur déduit le niveau de la position :

- sous un statut, les clés sont des versions ;
- sous une version, des modules ;
- sous un module, des entités.

Au même niveau, les clés réservées sont celles du moteur, `environment`,
`release_notes`, `description`, `title`, `languages` ; toutes les autres
sont des identifiants. Un identifiant qui reprend une clé réservée de son
niveau est refusé à l'ingestion.

## 2.10 Les défauts du poste informatique (D1114)

Ce qu'un projet n'écrit pas, le poste informatique le porte, la machine
qui fait tourner l'instance. Le tiny (le cas 1) ne
déclare que son modèle et un environnement ; le reste vient des défauts :

- **la journalisation** : sans `logging:`, les traces vont sur la sortie
  standard, en mode `verbose` ;
- **le nettoyage** : sans `cleanup:`, rien, la sortie standard ne laisse
  aucun fichier ;
- **la langue** : sans `languages:`, la langue est la localisation du
  poste informatique, et les
  textes s'écrivent en texte simple (D1101) ;
- **le connecteur** : sans bloc `connectors:`, `storage: sqlite` désigne
  un connecteur implicite dont le nom, la famille et la classe sont
  `sqlite` (D1093). Le connecteur d'un fichier CSV est implicite lui
  aussi : la forme courte d'une reprise nomme la classe,
  `legacy: csv[personne]`, et le fichier porte le nom de l'entité,
  `personne.csv` (D2001). Son dossier vient de la variable
  d'environnement `SYNCYTIUM_CSV_DIRECTORY` ; le fichier est en UTF-8,
  le point-virgule pour séparateur, les entêtes en première ligne
  (D2002). La variable doit être définie : absente, c'est une erreur
  de démarrage (D2003) ;
- **la première clé** : `from: Syncytium-1.0` reste écrite (D1083).

L'inventaire complet des défauts du socle est dans
[05-defauts.md](05-defauts.md).

## 2.11 La liste à un seul élément (D2085)

Beaucoup de clés attendent une liste, et n'en reçoivent souvent qu'un
élément : une identité à un seul champ, un rapport à un seul
destinataire. Les crochets sont alors facultatifs, et la valeur s'écrit
seule.

```yaml
# L'identité d'un véhicule, à un seul champ : sans crochets
identity: immatriculation

# Le tri d'une liste d'écritures, à trois champs : les crochets s'imposent
sort: [date_comptable, montant, numero]
```

- **les deux écritures se valent** : `identity: [immatriculation]` et
  `identity: immatriculation` désignent la même liste, à un élément ;
- **à plusieurs éléments, la liste s'écrit** : entre crochets, ou en
  bloc ;
- **la règle vaut pour toute clé qui attend une liste** (D2063, D2076,
  D2084) : `operations: migrate`, `actions: notify`, `exports: pdf`,
  `when: migration`, `to: commercial` ;
- **un élément garde les crochets qui lui sont propres** :
  `exports: pdf[order_sheet]` nomme un modèle, `partition:
  ECKTNUMERO[10000]` une plage. Ces crochets-là ne sont pas ceux d'une
  liste.

Les cas écrivent la forme sans crochets.
