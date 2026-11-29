# La sauvegarde et la restauration

> **La sauvegarde** est la copie datée d'une instance entière, sa
> base, ses fichiers et sa configuration, vers une destination où elle
> est gardée un temps. **La restauration** en refait une application
> qui fonctionne ([glossaire](../../glossaire.md)).

La réplication protège d'une panne ; elle ne protège pas d'une erreur.
Une suppression faite par mégarde le lundi est répliquée le lundi. Il
faut donc aussi pouvoir revenir à hier, ou à la semaine dernière :
c'est le rôle de la sauvegarde. Elle n'a de valeur que si elle se
restaure, et la restauration a une particularité : elle se joue quand
l'application ne va plus, ou n'existe plus. Ce fichier suit ce chemin :
ce qu'une sauvegarde contient, sa déclaration, sa place au module
d'administration, puis la restauration, la vérification d'une
sauvegarde, et un usage inattendu, la sauvegarde comme gabarit d'une
application nouvelle. Les décisions citées entre parenthèses renvoient
au [registre](../../conception.md).

## Le sommaire

- [Ce qu'une sauvegarde contient](#ce-quune-sauvegarde-contient)
- [La déclaration](#la-déclaration)
- [Au module d'administration](#au-module-dadministration)
- [La restauration](#la-restauration)
  - [Hors de l'application](#hors-de-lapplication)
  - [Une image à sa propre vie](#une-image-à-sa-propre-vie)
  - [La rotation des clés, enchaînée](#la-rotation-des-clés-enchaînée)
  - [Trois restaurations à ne pas confondre](#trois-restaurations-à-ne-pas-confondre)
- [Vérifier une sauvegarde](#vérifier-une-sauvegarde)
- [Les bibliothèques d'applications](#les-bibliothèques-dapplications)

## Ce qu'une sauvegarde contient

Une sauvegarde réunit trois choses, prises ensemble (D727) :

- **la base**, dupliquée par le connecteur de stockage : la méthode
  `duplicate_instance` de son contrat (D680) ;
- **les fichiers des entités** : les binaires que les utilisateurs ont
  déposés, et qui ne vivent pas en base (D164) ;
- **la configuration** : la description telle qu'elle est servie.

Les trois vont ensemble parce qu'aucune ne se relit sans les autres :
une base sans sa description ne dit pas ce que ses colonnes portent, et
un enregistrement sans son fichier joint est incomplet.

## La déclaration

La sauvegarde se déclare à l'environnement. Elle dit trois choses
(D727) : où va l'archive, à quel rythme, et combien de temps elle se
garde. Aucun cas du dépôt ne la déclare : l'exemple est d'illustration.

```yaml
# La sauvegarde
# Une archive de l'instance chaque nuit à quatre heures, après la reprise ; une archive de plus de trente jours est
# supprimée.
backup:
  destination: zip:${SYNCYTIUM_BACKUP_DIRECTORY}
  every: daily[04:00]
  retention: 30d
```

| La clé | Ce qu'elle porte |
|---|---|
| `destination:` | où va l'archive : un fichier zip dans un dossier, ou un espace de stockage que nomme un connecteur |
| `every:` | le rythme, écrit comme tout calendrier |
| `retention:` | la durée de garde : l'archive échue est supprimée |

Sans cette déclaration, il n'y a pas de sauvegarde, et Syncytium le
dit. C'est le cas de l'entrepôt (le cas 5) : son guide d'exploitation
porte la fiche « sauvegarder » avec la mention « procédure non
disponible », et nomme la clé qui la rendrait disponible (D1476).

## Au module d'administration

La sauvegarde est une entrée du menu d'administration (D751). Elle
montre les archives, et permet d'en déclencher une sans attendre le
rythme déclaré. La date de la dernière archive paraît aussi à
[la santé](05-sante.md#ce-que-la-santé-montre-par-priorité).

## La restauration

### Hors de l'application

La restauration n'est pas un écran (D751). Quand on restaure,
l'application est peut-être hors d'usage, ou sa machine perdue : le
geste ne peut pas dépendre d'elle. C'est donc une commande de
Syncytium, lancée sur la machine. Les commandes sont réunies dans
[les commandes](10-commandes.md).

### Une image à sa propre vie

Une sauvegarde restaurée ne « revient » pas quelque part : elle devient
une application à part entière (D728).

- **l'adresse où elle sera servie se donne au moment du geste** ;
- **l'application restaurée est une application comme les autres** :
  elle a sa base, ses fichiers, sa configuration, et vit dès lors sa
  vie.

Ce principe ouvre trois usages, avec le même geste :

| L'usage | Ce que l'on fait |
|---|---|
| reprendre après un sinistre | restaurer la dernière archive sur une machine neuve, à l'adresse de la production |
| consulter le passé | restaurer une archive ancienne à une autre adresse, à côté de la production, pour y lire ce qui a changé depuis |
| cloner | restaurer l'archive de la production comme un environnement d'essai |

### La rotation des clés, enchaînée

La clé de chiffrement d'une instance dépend de son environnement et de
sa machine. Une application restaurée vit peut-être ailleurs : ce
qu'elle tient chiffré ne se lirait plus. Chaque restauration enchaîne
donc une rotation des clés (D730) : le fichier des variables et les
valeurs chiffrées sont rechiffrés sous la clé du nouveau lieu. Voir
[la rotation des clés](../09-moteur/07-secrets.md#la-rotation-des-clés).

### Trois restaurations à ne pas confondre

Le mot sert à trois gestes, qui n'ont ni le même objet, ni le même
lieu :

| La restauration | Ce qu'elle rétablit | Où elle se fait | Où la lire |
|---|---|---|---|
| d'une instance | l'application entière, depuis une archive | hors de l'application, par une commande (D751) | ici |
| d'une version | l'application revient à la version antérieure, après une migration de version | dans l'application, par l'opération `restore` (D2136) | [la restauration](../09-moteur/03-migration.md#la-restauration) |
| d'un enregistrement | un enregistrement revient à un état de son historique | dans l'application, par l'administrateur seul, tracée (D171) | [l'historisation](../02-modele/04-vie.md#lhistorisation) |

## Vérifier une sauvegarde

Une archive que l'on n'a jamais restaurée n'est pas encore une
sauvegarde : c'est une promesse. La vérifier, c'est la restaurer pour
voir (D1450) :

- l'archive est restaurée dans une sandbox, à l'écart de la
  production ;
- l'application ainsi obtenue est ouverte, et contrôlée.

C'est l'une des fiches de procédure du guide d'exploitation : celle qui
prouve que les sauvegardes servent.

## Les bibliothèques d'applications

Une sauvegarde est une application entière, prête à revivre ailleurs.
Elle peut donc se distribuer : une application type, sauvegardée,
devient un **gabarit** que d'autres installent (D729). À la
restauration d'un gabarit, deux chemins :

- **l'assistant d'initialisation** demande les paramètres clés du
  nouveau lieu : le stockage, les connecteurs. Il enchaîne la saisie
  des secrets, qu'il chiffre lui-même (D902) ;
- **le stockage `sqlite` natif** n'appelle aucune question :
  l'application démarre seule, sur un fichier.

Une petite entreprise peut ainsi partir d'une application existante
plutôt que d'une page blanche. Syncytium est sous licence AGPL : ces
gabarits ont vocation à circuler.
