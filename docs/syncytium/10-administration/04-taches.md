# La supervision des tâches

> **La supervision des tâches** est l'écran du module d'administration
> où l'administrateur suit la file des tâches et agit sur elle :
> annuler, reporter, relancer, tout mettre en pause
> ([glossaire](../../glossaire.md)).

Chaque exécution d'une opération est une tâche, et toutes les tâches
passent par une file. Le chapitre 6 dit ce qu'est une tâche : son
mode, son état, sa progression, son résultat. Reste à savoir qui veille
sur la file. Une tâche peut échouer en pleine nuit, s'attarder, ou
arriver au mauvais moment ; et Syncytium ne rejoue rien de lui-même.
Quelqu'un doit donc voir, et décider : c'est l'administrateur, depuis
la supervision. Ce fichier dit ce qu'elle montre, ce qu'elle permet sur
une tâche puis sur la file entière, comment elle invalide un résultat
gardé, et pourquoi chaque action y porte un motif. Les décisions citées
entre parenthèses renvoient au [registre](../../conception.md).

## Le sommaire

- [Ce que la supervision montre](#ce-que-la-supervision-montre)
- [Agir sur une tâche](#agir-sur-une-tâche)
  - [Annuler, reporter, reprioriser](#annuler-reporter-reprioriser)
  - [Relancer](#relancer)
- [Agir sur la file entière](#agir-sur-la-file-entière)
- [Invalider un résultat gardé](#invalider-un-résultat-gardé)
- [Chaque action porte son motif](#chaque-action-porte-son-motif)

## Ce que la supervision montre

La supervision est une solution intégrée : Syncytium s'administre avec
ses propres mécanismes, des listes et des tableaux de bord sur les
entités du module (D56). Elle montre deux choses :

- **la file**, telle qu'elle est : les tâches en attente, celles qui
  s'exécutent, chacune avec son état et sa progression. La progression
  est celle que la tâche notifie elle-même, un message, une position,
  une limite (D55, D1861) ;
- **le journal des exécutions** : pour chaque tâche achevée, son issue,
  un succès, un échec ou une exception (D56).

Ce qu'est une tâche, et la file qui la porte, est au chapitre 6 :
[la file](../06-operations/05-taches.md#la-file).

## Agir sur une tâche

### Annuler, reporter, reprioriser

Sur une tâche qui n'a pas encore commencé, l'administrateur a trois
gestes (D56) :

| Le geste | Ce qu'il fait |
|---|---|
| annuler | la tâche quitte la file, sans s'exécuter |
| reporter | la tâche s'exécutera plus tard |
| reprioriser | la tâche change de rang dans la file : elle passe avant d'autres, ou après |

### Relancer

Une tâche en échec n'est pas rejouée d'office. Par défaut, une
opération s'exécute une fois (D57) :

- **il n'y a pas de nouvel essai automatique** : un échec, même
  passager, attend une décision humaine ;
- **il n'y a pas de retour en arrière des effets** : un mail parti ne
  se rappelle pas ;
- **la relance est manuelle**, depuis la supervision.

L'administrateur relance toute tâche. Le déclencheur d'une opération
ne relance que celle dont le contrat permet le rejeu, `repeatable`, et
qui a épuisé ses essais (D88) : voir
[l'exécution](../06-operations/05-taches.md#lexécution).

Dans l'entrepôt (le cas 5), l'anonymisation des contacts échus tourne
le premier du mois, à trois heures. Supposons qu'elle échoue, parce que
la base ne répondait pas. Au matin, l'administrateur la trouve en échec
dans le journal des exécutions. Il vérifie la base à la santé, puis
relance la tâche. Rien ne s'est rejoué entre-temps.

La même règle vaut après un arrêt brutal du serveur : une tâche
surprise en cours est notée interrompue, et attend la relance de
l'administrateur. Voir
[le redémarrage après un arrêt brutal](../09-moteur/06-demarrage.md#le-redémarrage-après-un-arrêt-brutal).

## Agir sur la file entière

Trois contrôles agissent sur toutes les tâches à la fois. Ce sont des
freins d'urgence (D61) :

| Le contrôle | Ce qu'il fait |
|---|---|
| tout annuler | toutes les tâches en attente quittent la file |
| tout mettre en pause | plus aucune tâche ne démarre |
| tout relancer | la file reprend |

La pause demande une précision : elle arrête les démarrages, elle
n'annule pas ce qui s'exécute. Une tâche en cours va à son terme, et
ses effets sont acquis (D57).

Le moteur emploie lui-même ce mécanisme. Avant une migration de
version, il laisse la tâche en cours se terminer et met les autres en
attente : voir
[avant de démarrer : les tâches](../09-moteur/03-migration.md#avant-de-démarrer--les-tâches).
Les contrôles globaux donnent le même geste à l'administrateur, à la
demande.

## Invalider un résultat gardé

Une opération déterministe rend toujours le même résultat pour les
mêmes paramètres. Le moteur garde donc ce résultat : un second appel
identique le reçoit, sans nouvelle exécution, tant que dure la fenêtre
de déterminisme. Le déterminisme est une promesse du code ; si la
réalité la contredit, l'administrateur a une soupape (D60) :

- **il invalide le résultat gardé**, sans exécuter l'opération ;
- **le prochain appel la ré-exécute**, et son résultat remplace
  l'ancien.

L'invalidation a trois grains :

| Le grain | Ce qui est invalidé |
|---|---|
| une opération et ses paramètres | le seul résultat de cet appel |
| une opération | tous ses résultats gardés, quels que soient les paramètres |
| tout | les résultats gardés de toutes les opérations |

Invalider n'est pas relancer. La relance exécute maintenant ;
l'invalidation ne fait rien d'autre qu'oublier, et laisse le prochain
appel exécuter. Le déterminisme lui-même ne se règle pas : il est au
contrat du hook de l'opération (D904, D905), comme le dit
[ce qui se règle, et où](../09-moteur/08-disponibilite.md#ce-qui-se-règle-et-où).

## Chaque action porte son motif

Aucune action de supervision n'est anonyme. Chacune est journalisée,
et les actions globales plus encore (D62) :

- **qui** a agi, **quoi**, **quand** ;
- **pourquoi** : un motif, fait d'une catégorie et d'une note libre.
  La catégorie dit la nature de l'intervention, un blocage, une
  anomalie, une mise à jour ; elle sert à filtrer et à alerter.

Ces actions sont des actes privilégiés : elles se tracent dans
l'entité d'audit du module d'administration (D1817). Un administrateur
qui met la file en pause un vendredi soir, avant une intervention sur
le serveur, laisse donc une ligne lisible : son nom, l'heure, la
catégorie « mise à jour » et sa note. Voir
[les actes privilégiés](../07-securite/08-audit.md#les-actes-privilégiés).
