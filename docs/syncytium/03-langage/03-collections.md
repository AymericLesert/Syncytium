# Les collections

> **Une collection** est une valeur à plusieurs éléments : une liste, une
> composition, une association ([glossaire](../../glossaire.md)).

Une commande a ses lignes, un véhicule ses consommations : certaines
valeurs du modèle en réunissent plusieurs. Les types de ces collections,
`list of` et `range of`, sont décrits dans
[le modèle](../02-modele/07-liens.md). Ce fichier dit ce que le langage en
fait : les résumer, les interroger, les combiner, les adresser par la
clé.

## Le sommaire

- [Les fonctions d'agrégation](#les-fonctions-dagrégation)
  - [Les trois formes](#les-trois-formes)
  - [`group` et `sort`](#group-et-sort)
- [L'appartenance et la projection](#lappartenance-et-la-projection)
- [Les opérations ensemblistes](#les-opérations-ensemblistes)
- [La liste littérale et `list(…)`](#la-liste-littérale-et-list)
- [La source d'une reprise, une collection](#la-source-dune-reprise-une-collection)
- [L'accès par la clé](#laccès-par-la-clé)

## Les fonctions d'agrégation

> **Une fonction d'agrégation** résume les éléments d'une collection en
> une valeur : `sum`, `count`, `max`… À ne pas confondre avec l'agrégat,
> l'enregistrement et ce qu'il possède ([glossaire](../../glossaire.md)).

La collection est un type : elle porte ses fonctions d'agrégation en
méthodes (D580). Dans la parenthèse, l'élément est le contexte implicite :
`lignes.sum(montant)` additionne le montant de chaque ligne.

Les fonctions d'agrégation sont :

- `sum`, `count()`, `avg`, `min`, `max` ;
- `first`, `last` ;
- `any` et `all` : au moins un élément, ou tous, vérifient la condition
  (D1575, D1576) ; sans argument, `lignes.any()` dit que la collection
  n'est pas vide (D1577) ;
- `list`, qui rend la liste des valeurs, une `list of <type>` (D965).

Une fonction d'agrégation reçoit une valeur ou une condition (D887) :

- **celle qui porte une valeur** se lit « valeur if condition » :
  `lignes.sum(montant if statut = "en_cours")` ;
- **celle qui n'en porte pas** reçoit la condition seule :
  `nomenclature.count(nature = "composant")`, `lignes.any(…)`,
  `lignes.all(…)` ;
- **`count()` sans argument** compte le tout.

Le véhicule calcule son kilométrage courant par deux fonctions
d'agrégation :

```yaml
# Le kilométrage courant : le plus grand compteur vu, par deux fonctions d'agrégation et un if suffixé
km_courant:
  type: integer
  formula: entretiens.max(km) if entretiens.max(km) > consommations.max(total_km) else consommations.max(total_km)
  label: Kilométrage courant
  hint: Le plus grand compteur vu — consommations et entretiens confondus.
```

### Les trois formes

Selon l'endroit où elle s'écrit, une fonction d'agrégation prend l'une
de trois formes (D1570) :

- **la méthode de la collection**, partout où une collection est nommée :
  `lignes.sum(montant)` ;
- **la forme contextuelle**, dans les seules surfaces qui portent leur
  collection — le graphique, le tableau croisé, les totaux d'une liste :
  `sum(montant)` porte sur les enregistrements affichés (D517) ;
- **la fonction libre**, sur deux valeurs ou plus, sans collection :
  `max(0, total)` (D576, D587).

```yaml
# Le graphique des mouvements : la forme contextuelle, sur les mouvements affichés
y: [ sum(quantite if sens = "entree"), sum(quantite if sens = "sortie") ]
```

La méthode s'écrit sur la collection des enregistrements, la valeur entre
les parenthèses : `lignes.sum(montant)`, jamais `lignes.montant.sum()`
(D1585). `sum(lignes.montant)` est une erreur d'ingestion, qui indique la
méthode à employer.

### `group` et `sort`

Deux méthodes préparent une collection avant de la résumer :

- **`group(champ, …)`** regroupe : une cellule par combinaison des
  champs nommés ; la fonction qui suit s'évalue par cellule, et le
  résultat est un hypercube aux dimensions de ces champs (D1015) ;
- **`sort(champ, …)`** trie ; `first()` et `last()` sans argument rendent
  alors la tête ou la queue de la liste triée :
  `commandes_vente.sort(owner.date).last().client` (D1017).

```yaml
# Le contrôle du stock : la somme des entrées moins les sorties, par emplacement et par article
formula: 'mouvements.group(emplacement, article).sum(sens.select(entree: quantite, sortie: -quantite))'
```

`group` et `sort` ont aussi leur propriété sur une association dérivée,
`group:` et `sort:` (D1016, D1017, [les champs](../02-modele/03-champs.md)).

## L'appartenance et la projection

Résumer une collection n'est pas tout : une expression veut parfois
savoir si un élément s'y trouve, ou n'en retenir qu'un champ. Deux
opérateurs l'interrogent ainsi :

- **l'appartenance**, `in` : `<élément> in <collection>`,
  `me in fournisseurs` ; sa négation s'écrit `not in` (D888, D1572) ;
- **la projection**, le point : `<collection>.<champ>` rend la
  collection des valeurs de ce champ, `lignes.article` ; elle sert
  l'appartenance d'une valeur, `me.code in fournisseurs.code` (D889).

## Les opérations ensemblistes

> **Une opération ensembliste** combine deux collections du même type :
> la réunion, l'intersection, la différence ([glossaire](../../glossaire.md)).

Ces opérations s'écrivent en méthodes de la première collection, la
seconde en argument (D1575) :

- `a.union(b)`, les éléments de l'une ou de l'autre ;
- `a.intersect(b)`, les éléments communs ;
- `a.except(b)`, les éléments de `a` absents de `b` ;
- `a.xor(b)`, les éléments d'un seul des deux côtés, comme le `xor` des
  booléens.

Leur résultat retire ses doublons et garde l'ordre de la première
collection (D1585).

```yaml
# Les articles commandés absents du dépôt : la différence de deux projections
manquants:
  type: list of technique.article
  formula: lignes.article.except(depot.niveaux.article)
```

## La liste littérale et `list(…)`

Une liste ne vient pas toujours du modèle : une formule peut en écrire
une, ou la construire. Deux écritures font ainsi une liste à partir de
valeurs :

- **la liste littérale** écrit des valeurs en dur, entre crochets
  (D1572) ; ses valeurs sont du même type, ou promues sans perte, et
  elle se lit telle quelle,
  sans retirer de doublon ;
- **le constructeur `list(a, b, …)`** assemble des valeurs calculées
  (D971, D579, D659).

```yaml
# La ligne en retard : le statut n'est ni soldé ni terminé
en_retard:
  type: boolean
  formula: delai_expedition < context.today and statut not in ["soldee", "terminee"]
```

Une formule qui commence par `[` se met entre apostrophes, sinon le YAML
la lit comme une liste.

Le constructeur `list(…)` suit cinq règles :

- les vides tombent, le nul comme la chaîne vide ;
- l'ordre des arguments est gardé ;
- les doublons sont retirés, le premier des égaux garde sa place ;
- les arguments sont du même type, ou promus sans perte (D581) ;
- le résultat est une `list of <ce type>`.

```yaml
# Les matières de l'article : neuf colonnes de la source en une liste
matieres:
  formula: >-
    list(ARCTCODMA1, ARCTCODMA2, ARCTCODMA3, ARCTCODMA4, ARCTCODMA5, ARCTCODMA6, ARCTCODMA7, ARCTCODMA8,
    ARCTCODMA9)
  description: Les neuf colonnes des matières en une liste ; les vides et les doublons tombent.
```

## La source d'une reprise, une collection

À la source d'une reprise, l'entité décrite est une collection (D965,
D966). Un calculé lit une autre entité de la source par `first` ou
`list`, avec son filtre :
`PARAM_EMPLACEMENTS.first(PACTEXT140 if PACTEXT210 = …)`. Le résultat est
mis en cache par critères, le temps d'un passage. Au modèle, la règle
reste qu'un calcul ne lit jamais une entité entière (D891).

## L'accès par la clé

Une collection s'adresse aussi par la clé de ses éléments, entre crochets
(D841). `collection[<expression>]` rend l'élément dont l'identité vaut
l'expression :

```yaml
# Le nombre de jours : nul sur la première ligne, la précédente atteinte par la clé
nb_jours:
  type: duration
  formula: date - owner.consommations[me.numero - 1].date if numero > 1
```

- **l'identité doit être déclarée** : la consommation porte
  `identity: numero`, la clé au sein de son possesseur ;
- **une clé absente rend le nul** ;
- **une clé composée** s'écrit une valeur par champ, `collection[v1, v2]`
  (D842) ;
- **une composition ne voit que ses éléments** : `owner.consommations[…]`
  ne regarde jamais un autre véhicule ;
- **l'étendue globale passe par l'entité**, la clé des parents en tête,
  `transport.consommation[…]` (D842) ;
- **une identité nommée**, autre que la première, se cite par son nom,
  `factures[numero: v]` ; la première se vise sans nom (D1550).
