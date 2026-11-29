# Les arbitrages du chapitre 10

*Cette page accompagne le chapitre 10,
[l'administration et l'exploitation](syncytium/10-administration/README.md),
écrit d'un trait le 29/11/2026 (D2215). Elle porte les huit points que
le registre ne permet pas de trancher : trois décisions qui se
contredisent, trois lectures jamais confirmées, deux manques. Tout le
reste a été tranché d'après le registre et marqué mien, dans D2215. La
page se retire quand ses points sont clos.*

## Le sommaire

1. [Une ligne de commande refusée le lundi](#1-une-ligne-de-commande-refusée-le-lundi)
2. [Le staging, le lendemain de la copie](#2-le-staging-le-lendemain-de-la-copie)
3. [Le guide d'exploitation, le jour de l'installation](#3-le-guide-dexploitation-le-jour-de-linstallation)
4. [La sauvegarde de l'entrepôt, chaque nuit](#4-la-sauvegarde-de-lentrepôt-chaque-nuit)
5. [Une version à l'essai que personne n'ouvre pendant huit jours](#5-une-version-à-lessai-que-personne-nouvre-pendant-huit-jours)
6. [Les noms du module `_migration`](#6-les-noms-du-module-_migration)
7. [Le serveur de l'entrepôt est perdu](#7-le-serveur-de-lentrepôt-est-perdu)
8. [Faire tourner les clés du staging](#8-faire-tourner-les-clés-du-staging)

## 1. Une ligne de commande refusée le lundi

*Où.* [Une ligne refusée, d'un passage à l'autre](syncytium/10-administration/09-migration.md#une-ligne-refusée-dun-passage-à-lautre).

*L'exemple.* Dans l'entrepôt, une ligne de commande de PMI cite un
article que l'entrepôt ne connaît pas. Le passage de la nuit de lundi
la refuse. Mardi, l'article est créé dans PMI. Le passage de la nuit de
mardi relit la ligne.

*Ce qui s'oppose.* D181 à D184, de juin, décrivent un stock de rejets à
statuts : une ligne refusée est « en anomalie », et **<u>elle n'est
jamais retentée sans une décision de l'administrateur</u>**, qui la
passe « à reprendre » ou « ignoré ». D1032 et D1059, de septembre,
disent l'inverse : la ligne refusée n'est pas enregistrée, ses motifs
sont gardés, et chaque passage la relit avec le reste. D2018 a renvoyé
le choix à ce chapitre. Le texte porte D1032 et D1059, comme le
chapitre 9.

*La question.* Mardi soir, que fait le passage de la ligne refusée
lundi ?

1. Il la relit d'office, et elle entre : D1032 et D1059 remplacent
   D181 à D184. Il n'y a aucun statut à tenir à la main.
2. Il la relit d'office, et elle entre ; mais l'administrateur peut
   marquer une ligne « ignorée », pour qu'une anomalie connue sorte des
   rapports. Seul ce statut de D183 demeure.
3. Il ne la relit pas : la ligne attend que l'administrateur la passe
   « à reprendre », comme D183 le disait.

*Ma recommandation.* La réponse 1 : c'est ce que le chapitre 9, validé,
décrit déjà, et la source fait foi, ce qui ôte son objet au retour
arrière de D184.

## 2. Le staging, le lendemain de la copie

*Où.* [La copie d'un environnement](syncytium/10-administration/06-environnements.md#la-copie-dun-environnement).

*L'exemple.* Dans l'entrepôt, la version 1.0.0.1 est déposée un lundi
dans `versions/beta/`. Syncytium copie la base de la production dans le
staging. Le mardi, un utilisateur modifie une fiche en production.

*Ce qui s'oppose.* D113, de juin, donne deux modes à la synchronisation
de la production vers le staging : différé, la copie refaite à la
demande ; et synchrone, où **<u>chaque écriture de la production est
reportée au staging, traduite vers sa version</u>**. D2164 et D2168, de
novembre, ne connaissent que la copie au dépôt et la recharge à la
demande ; D744 dit qu'une réplication ne traduit jamais d'une version à
une autre. Le texte ne porte que la copie à la demande.

*La question.* Le mercredi, le staging voit-il la modification faite
mardi en production ?

1. Non. Le staging garde sa copie du lundi ; pour la rafraîchir,
   l'administrateur recharge la version, ou copie l'environnement. Le
   mode synchrone de D113 tombe.
2. Oui, si l'environnement le déclare : le mode synchrone de D113
   demeure, à côté de la copie.

*Ma recommandation.* La réponse 1 : un essai doit rester maître de ses
données, que l'on réinitialise à la demande (D2164).

## 3. Le guide d'exploitation, le jour de l'installation

*Où.* [Le guide d'exploitation](syncytium/10-administration/11-documentation.md#le-guide-dexploitation).

*L'exemple.* L'entrepôt vient d'être installé. Aucun administrateur
n'existe encore, l'authentification par Microsoft 365 n'est pas
validée. Le guide d'exploitation est généré ce jour-là.

*Ce qui s'oppose.* D1459, d'octobre : le mot de passe du mode safe est
fixé à l'installation, et **<u>il est présent en clair dans le guide
d'exploitation</u>**, jusqu'à ce qu'un administrateur existe ; ensuite
il n'est plus accessible. D2163 et D2164, de novembre : il n'y a qu'un
compte de secours, pour l'amorçage, le bris de glace et le mode safe ;
son mot de passe vit dans les variables d'environnement, chiffré comme
tout secret, et le clair est refusé. Le texte dit seulement que le
guide porte le mode safe, le dernier recours.

*La question.* Le guide d'exploitation de ce jour-là montre-t-il le
mot de passe du compte de secours ?

1. Oui, en clair, tant qu'aucun administrateur n'existe ; il cesse de
   le montrer ensuite. D1459 demeure.
2. Non, jamais. Le guide nomme la variable qui le porte, et dit
   comment le relire sur la machine, par `syncytium decrypt`. Le mot de
   passe est un secret comme les autres.

*Ma recommandation.* La réponse 2 : un seul patron pour tous les
secrets, et un compte de secours qui sert encore, des années plus tard,
le jour où l'annuaire ne répond plus.

## 4. La sauvegarde de l'entrepôt, chaque nuit

*Où.* [La déclaration](syncytium/10-administration/07-sauvegarde.md#la-déclaration).

*L'exemple.* L'entrepôt veut une archive chaque nuit à quatre heures,
après la reprise de deux heures, et la garder trente jours.

*Ce qui n'a pas été confirmé.* D727 dit ce qu'une sauvegarde contient,
sa destination et sa rétention ; elle laisse l'écriture « en
proposition ». Le chapitre 1 ne compte pas `backup:` parmi les clés
d'un environnement. Le texte porte ma proposition : **<u>un bloc
`backup:`, au fichier de l'environnement, avec `destination:`,
`every:` et `retention:`</u>**. Le rythme, `every:`, est de moi : D727
ne le dit pas.

```yaml
# La sauvegarde
# Une archive de l'instance chaque nuit à quatre heures, après la reprise ; une archive de plus de trente jours est
# supprimée.
backup:
  destination: zip:${SYNCYTIUM_BACKUP_DIRECTORY}
  every: daily[04:00]
  retention: 30d
```

*La question.* Comment l'entrepôt déclare-t-il cette sauvegarde ?

1. Par ce bloc, tel quel : la destination, le rythme et la rétention
   au même endroit, dans le fichier de l'environnement.
2. Par `backup:` pour la destination et la rétention seules ; le
   rythme se déclare ailleurs, comme une opération périodique.
3. Autrement.

*Ma recommandation.* La réponse 1 : tout se lit au même endroit, à
l'image de `replication:`, qui porte son mode et son rythme (D726).

## 5. Une version à l'essai que personne n'ouvre pendant huit jours

*Où.* [La suppression est un geste](syncytium/10-administration/06-environnements.md#la-suppression-est-un-geste).

*L'exemple.* Dans l'entrepôt, la version 1.0.0.1 est à l'essai sur le
staging. En août, personne ne l'ouvre pendant huit jours.
`sandbox.retention` vaut sept jours, sa valeur de départ.

*Ce qui n'a pas été confirmé.* D912 fait supprimer d'office l'instance
d'une sandbox restée inactive, après l'avoir annoncé la veille. Elle a
été prise quand la sandbox était un statut à part, avec son dossier.
Depuis, le staging est la sandbox des versions `beta`, et chaque
version à l'essai a son instance (D2168, D2208). Le texte applique D912
telle quelle : **<u>au huitième jour, l'instance de la 1.0.0.1 est
supprimée, alors que la version reste déposée dans
`versions/beta/`</u>**.

*La question.* Au huitième jour, que devient l'instance de la 1.0.0.1 ?

1. Elle est supprimée d'office, annoncée la veille au mail des faits
   marquants. La version reste déposée ; l'administrateur recrée
   l'instance par la recharge. D912 vaut toujours.
2. Elle reste. Tant que la version est dans `versions/beta/`, son
   instance vit ; elle ne disparaît que par la commande, ou avec le
   retrait de la version. La rétention d'inactivité tombe.

*Ma recommandation.* La réponse 1 : c'est ce que D912 a arrêté, la
veille laisse le temps d'intervenir, et la recharge refait l'instance.

## 6. Les noms du module `_migration`

*Où.* [Le modèle](syncytium/10-administration/09-migration.md#le-modèle).

*L'exemple.* Le module `_migration` nomme ses entités et ses champs en
français : `passage`, `cle`, `anomalie_modele`, `colonnes_decrites`,
les états `en_cours` et `reussi`. L'entité système `user` les nomme en
anglais : `first_name`, `account_type`, les états `active` et
`locked`.

*Ce qui n'a pas été confirmé.* Les noms du module sont de moi, **<u>en
proposition jusqu'à la documentation structurée</u>** (D1021) : nous y
sommes. D335 veut la structure de la configuration en anglais, et la
sémantique métier dans la langue du modèle. Le module est du socle : il
est servi à toutes les applications, quelle que soit leur langue. Le
texte garde les noms français.

*La question.* Dans quelle langue le module `_migration` nomme-t-il ses
entités et ses champs ?

1. En français, tels qu'ils sont écrits : `_migration.passage`.
2. En anglais, comme `user` : les noms sont alors à arrêter ensemble,
   `_migration.run` pour un passage, par exemple.

*Ma recommandation.* La réponse 2 : un module du socle se traduit par
ses libellés, non par ses noms, et `user` montre déjà la voie.

## 7. Le serveur de l'entrepôt est perdu

*Où.* [La restauration](syncytium/10-administration/07-sauvegarde.md#la-restauration).

*L'exemple.* Un mardi, le serveur de l'entrepôt est perdu. L'archive
de la nuit est intacte. Une machine neuve est prête.

*Ce qui manque.* D751 dit que la restauration est une commande, hors
de l'application ; D728, que l'adresse où servir se donne au geste.
**<u>Aucune décision ne nomme cette commande</u>**, et la liste des
commandes ne la compte pas (D2098). `restore` nomme déjà une opération
du socle, celle qui ramène l'application à sa version antérieure
(D2136). D729 fait passer la restauration d'un gabarit par l'assistant
d'initialisation. Le texte dit « une commande », sans nom.

*La question.* Sur la machine neuve, que tape l'administrateur ?

1. `syncytium restore <archive>` : une commande à part, qui porte le
   même mot que l'opération du socle.
2. `syncytium init <archive>` : restaurer, c'est installer depuis une
   archive. La commande pose les mêmes questions que l'installation,
   puis enchaîne la rotation des clés.
3. Un autre nom.

*Ma recommandation.* La réponse 2 : un seul geste pour installer,
restaurer et cloner, et `restore` reste à l'opération.

## 8. Faire tourner les clés du staging

*Où.* [Ce que les commandes ont en commun](syncytium/10-administration/10-commandes.md#ce-que-les-commandes-ont-en-commun).

*L'exemple.* L'entrepôt a deux installations, la production et le
staging (D2221). Sur le même poste informatique tournent deux instances
d'exécution : l'une lancée sur `latest` et nommée `Prod`, l'autre
lancée sur la 1.0.0.1 et nommée `UAT` (D2234). L'administrateur veut
faire tourner les clés du staging seul. Il tape `syncytium rotate`.

*Ce qui manque.* `copy` et `document` nomment leur environnement.
`rotate`, `encrypt` et `decrypt` n'en nomment aucun (D708, D730) : ils
ont été décidés quand un poste informatique ne portait qu'une
instance. Le lancement, lui, nomme une version, qui précise son
environnement, et donne à l'instance un nom libre (D2234).
**<u>Rien ne dit comment une commande qui n'est pas un lancement sait
sur quel environnement elle agit</u>**. Le texte écrit ces commandes
telles qu'elles ont été décidées.

*La question.* Comment l'administrateur dit-il que `rotate` vise le
staging ?

1. Par l'environnement, en argument, toujours écrit :
   `syncytium rotate staging`, comme `syncytium copy production staging`.
2. Par le nom de l'instance d'exécution : `syncytium rotate UAT`. La
   commande agit sur l'environnement de cette instance.
3. Par une option, que l'on omet quand le poste informatique ne porte
   qu'un environnement : `syncytium rotate --environment staging`.

*Ma recommandation.* La réponse 1 : la clé de chiffrement est celle
d'un environnement, non d'une instance, et `copy` et `document` nomment
déjà leur environnement de cette façon.
