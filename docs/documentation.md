# La documentation générée par Syncytium

Ce document rassemble **les principes de la génération de la
documentation** : ce que Syncytium produit depuis la configuration,
pour qui, à partir de quoi, sous quelle forme, et ce que le concepteur
peut y ajouter. C'est le quinzième artefact préparatoire de la
documentation (Q58, le domaine 6 — D602), après
[configuration.md](syncytium/01-configuration/README.md) (D994) et
[le module `_migration`](syncytium/10-administration/09-migration.md) (D1028) ; il est ouvert le 04/10/2026
(D1118). **Il centralise les principes ; chaque artefact garde ce que
son élément apporte à la documentation** — l'entité et ses champs dans
[entity.md](syncytium/02-modele/02-entite.md), les hooks et leur `describe` dans
[hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks), les connecteurs dans
[connectors.md](syncytium/05-connecteurs/README.md), les dépendances dans
[security.md](syncytium/07-securite/README.md), les rapports de la reprise dans
[le module `_migration`](syncytium/10-administration/09-migration.md). Les décisions citées renvoient à la
[conception](conception.md). Les sections marquées *en proposition*
sont miennes, jusqu'à leur arbitrage.

## L'introduction — la documentation, partie visible du projet (D1137)

**« Le concept du projet repose sur la modélisation, la transformation
et la manipulation des données. Les données sont le cœur du système.
La documentation est la partie visible d'un projet. Historiquement, la
documentation est souvent un sujet peu traité ou insuffisamment
traité : à chaque exigence, un document est écrit et une étude est
faite. Le but du projet Syncytium est de construire un cadre pour
l'ensemble des documents qui caractérisent un projet, une application,
autour de la donnée — visant à automatiser et maintenir l'exploitation
du projet par les parties prenantes d'un projet ou par les membres
pouvant exiger ou demander des informations complémentaires. Ce cadre
doit permettre de construire la documentation et mettre à disposition
des informations avec différents niveaux de lecture. »** (l'auteur, le
08/10/2026 — D1137, D1138)

Ce que l'introduction fixe, et que le reste du document déroule :

- **la donnée au cœur** — tout document de Syncytium se tire du modèle
  de données, de ses règles et des données elles-mêmes (les trois
  sources, §1) ; ce qui n'en vient pas s'écrit en complément (D1122),
  jamais à part ;
- **un cadre pour l'ensemble des documents** — non pas un document
  par exigence, écrit puis oublié, mais les neuf documentations qui
  caractérisent une application (le contexte), tenues ensemble par
  une même matière ;
- **automatiser et maintenir** — la documentation se génère et vit
  avec la version servie (D333, D645, D1123) : elle ne se périme pas,
  elle n'attend personne ;
- **l'exploitation par les parties prenantes** — chaque lecteur (§3)
  y trouve sa vue, sous ses droits ; **et par ceux qui demandent des
  informations complémentaires** — l'édition préparée pour qui n'a pas
  de compte (§3), la question posée depuis l'écran (§25), l'assistant
  qui répond aux droits de celui qui l'interroge (D957) ;
- **construire la documentation, et mettre à disposition des
  informations** (D1138) — deux produits du même cadre : les documents
  (les neuf), et l'information servie sans document — le masque à
  l'écran, la réponse à une question, l'édition machine pour la BI et
  l'IA, le chiffre d'usage ;
- **différents niveaux de lecture** (D1138) — la même matière se lit
  de loin ou de près : la vue d'ensemble pour le décideur, le module
  pour l'opérateur, le détail pour le concepteur (les trois niveaux du
  modèle, §5 ; la générale, le module, l'écran de la fonctionnelle,
  §6) ; le lecteur choisit sa profondeur, le cadre garantit que chaque
  niveau résume exactement le suivant.

## Le contexte — les sept documentations (D1131)

Le 06/10/2026, l'auteur pose le contexte :

> « Une documentation d'abord fonctionnelle pour les utilisateurs, une
> documentation générale, des parties spécialisées avec des modes
> opératoires et des personas ; une documentation technique pour
> accéder à l'information (BI ou IA) comme le modèle de données, les
> règles et les données ; une documentation développeur pour utiliser
> les API, pour enrichir l'application et/ou pour étendre les
> composants disponibles ; une documentation d'architecture technique
> pour présenter les connexions entre l'application et son
> environnement ; une documentation réglementation (type RGPD) avec un
> référencement des données disponibles et des traitements liés ; une
> documentation promotionnelle pour exposer et vendre une application ;
> une documentation dédiée à la maintenance, à l'analyse des risques et
> à la recherche d'améliorations. »

**Sept documentations, puis neuf** — elles précisent les trois de
D333 : la fonctionnelle reste la première ; la technique se dédouble
(l'information, le développeur, l'architecture) ; trois naissent (la
réglementation, la promotion, la maintenance). Les arbitrages du
06/10 en ajoutent deux : **le projet et le support** (D1133) et **le
guide d'exploitation**, distinct du D.A.T. (D1134). Les masques (D209)
et les pièces de §14 à §25 sont des **formes** au service de ces neuf.
Les quatre parties qui suivent répondent aux quatre demandes du jour.

### 1. Le balayage — d'autres thèmes ?

Les sept couvrent ce que les décisions ont décrit. Quatre compléments :

- **la documentation du projet et du support** — le cycle de vie des
  versions (la promotion, la dépréciation, le Sunset — D340/D650), les
  notes de version, comment signaler une anomalie ou demander une
  évolution, le dépôt du client (D336) ; l'exemple de référence l'a
  (Procédures, Road map, F.A.Q.) — la F.A.Q., elle, est devenue une
  fonctionnalité du socle (§25, D1132). **La huitième documentation —
  acté** (D1133 : « le projet et le support est bien une huitième
  documentation ») ;
- **la formation** — un *usage* de la fonctionnelle plus qu'un type :
  les planches (§24), le parcours guidé (§19), les scénarios (§22)
  comme supports pédagogiques (D1129 — « le papier est une source de
  formation ») ; peut-être des exercices sur une instance d'essai ;
- **le D.A.T. et le guide d'exploitation — deux documentations, acté**
  (D1134) : « intimement liés mais [ils] couvrent des fonctions et des
  attendus distincts. Le D.A.T. est vu comme une description des
  inter-connexions entre l'application et son environnement + l'ensemble
  du paramétrage externe à l'application mais indispensable à son
  fonctionnement. Le guide d'exploitation explique l'installation, la
  configuration, la supervision et les opérations de maintenance. » Le
  D.A.T. est la quatrième documentation ; le guide d'exploitation (§17)
  **la neuvième** ; la septième garde l'analyse — les risques, les
  améliorations — et s'appuie sur les opérations que le guide explique
  (*ma lecture*) ;
- **la réglementation au-delà du RGPD** — l'accessibilité des écrans
  générés, les obligations légales du secteur (la conservation, la
  facturation), la sécurité comme obligation (les accès journalisés —
  D43, les dépendances — D924) : la cinquième s'élargirait en
  « réglementation et sécurité ».

### 2. Le classement — les sections et les pièces par documentation

| La documentation | Pour qui (§3) | Ce que ce document en dit déjà |
|---|---|---|
| **1. Fonctionnelle** — d'abord | l'utilisateur, le décideur | §6 la fonctionnelle (D1121 — les descriptions, les enchaînements, les opérations) ; §7 les masques ; §16 les enchaînements ; §19 le parcours guidé ; §22 les scénarios par personas ; §24 les modes opératoires ; §25 l'assistance — les questions et les réponses ; §14 l'export et l'import (le gabarit, la procédure) ; §15 le dictionnaire (par libellés) ; §5 la vue d'ensemble du modèle ; §9 les notes de version |
| **2. Technique — l'information (BI, IA)** | le concepteur, l'assistant IA, le décideur | §4 « Le dictionnaire de la donnée » — la donnée et la configuration du projet (D1241, D1243) ; §5 le modèle de données ; §15 le dictionnaire (par noms) ; §8 les données ; §9 les écarts calculés ; §2 le carburant ; la reprise ([le module `_migration`](syncytium/10-administration/09-migration.md)) ; le chat (D957) |
| **3. Développeur** | le technicien, le concepteur de l'application | §10 l'API (le chapitre 12 du premier §4, D1242) ; les hooks — l'inventaire et comment en écrire un (D1244) ; §14 les formats d'échange |
| **4. Le D.A.T. — l'architecture technique** : les inter-connexions et le paramétrage externe indispensable (D1134) | l'administrateur, le concepteur | §4 chapitre 1 — les environnements et les connecteurs ; §4 chapitre 11 — les dépendances ; les secrets et les variables (D944/D321) |
| **5. Réglementation** | l'usager, le DPO, l'administrateur | §18 la conformité — le registre (D698), la matrice des droits, la sécurité de l'instance |
| **6. Promotionnelle** | le prospect, le dirigeant | rien encore — la seule à faire naître |
| **7. Maintenance, risques, améliorations** — l'analyse | l'administrateur, le concepteur, le décideur | §23 les contrôles et la supervision, les optimisations ; §8 les données ; §20 la complétude ; §9 les écarts (le risque d'une version) |
| **8. Le projet et le support** (D1133) | le dirigeant, l'administrateur, l'utilisateur | §9 les notes de version ; le cycle de vie des versions (D340/D650/D1123–D1124) ; le dépôt du client (D336) ; signaler, demander, questionner, le support — §26, le rang 4, clos (D1347–D1391) |
| **9. Le guide d'exploitation** : l'installation, la configuration, la supervision, les opérations de maintenance (D1134) | l'administrateur | §17 le guide d'exploitation ; §23 les opérations de maintenance |
| *le socle de la génération* — transversal | — | §1 le principe ; §2 le carburant ; §3 les lecteurs ; §11 les formats ; §12 `documentation.yml` ; §13 le tiny et la méthode ; §21 la diffusion |

### 3. Les compléments — ce qui n'est pas encore décrit

**1. Fonctionnelle.** *La documentation générale* — la présentation de
l'application : l'entreprise, ce que l'application sert, les modules
et le schéma directeur (l'exemple de référence : « Présentation ») —
en textes complémentaires (D1122) ; *l'assistance* — les questions des
utilisateurs et leurs réponses, une fonctionnalité du socle (§25,
D1132), que complètent les messages de validation expliqués
(« pourquoi ce message ? » — D1116) ; *« mes droits »* — ce que
l'utilisateur peut faire, par
groupe ; *les notifications* — quand et pourquoi un mail arrive
(D108) ; *les documents produits* — les impressions et leurs gabarits
(D53) ; *la recherche* — ce qui se cherche et comment (D780).

**2. Technique — l'information.** *Une édition lisible par la
machine* — le méta-schéma et ses descriptions exportés (JSON ou YAML)
pour les outils de BI et pour l'IA : le mode d'emploi filtré par les
droits de D958, matérialisé ; *le modèle physique* — les tables et les
colonnes du storage par le `describe()` du connecteur (D630), la
correspondance du nom logique au stockage ; *les règles en un lieu* —
les validations, les calculés et leurs formules, les états, les
automatismes ; *l'historique* — comment lire les instantanés
(D168–D173) ; *les volumes et la diversité* par entité (D38–D39) ;
*l'accès pour la BI* — la lecture paginée (D22), l'export, les clés et
les identités.

**3. Développeur.** *Le contrat d'API* par version publiée (D99) :
l'authentification des comptes techniques (D28), l'épinglage (D98), la
pagination et les lots (D22), les tâches asynchrones (D24), les champs
exposés (D20), les erreurs (le 426 — D94), des exemples d'appel ;
*étendre* — les quatre familles de hooks ([hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks)) : écrire
un hook, son md (D778), la librairie d'exploration (D572/D599), le hook
d'interface listé (D918) ; les types et les composants personnalisés
(D359, D452) ; *enrichir* — la syntaxe de la configuration et le dépôt
du client (D336), le cycle des versions (D340) : c'est ici que la
documentation de référence de Syncytium entre (le point ouvert 11).

**4. Le D.A.T.** *Le schéma des connexions* — un diagramme calculé,
comme le modèle (D1119) : l'instance, son storage, l'authentification,
le SMTP, les bases d'origine de la reprise, les webhooks et les API
tierces, le LLM (D957), les postes informatiques ; *les environnements* et leur rôle
(production, staging, passif — D339, D112–D114), les flux et les ports
; **le paramétrage externe indispensable** (D1134) — les variables
d'environnement et les secrets (D321/D944/D902 : où ils vivent, qui les
tient), les comptes techniques chez les tiers (le fournisseur
d'identité, le SMTP, le LLM), les certificats (D919), les accès aux
bases d'origine, le DNS, le pare-feu ; le dimensionnement (D15) ; les
dépendances (D924). *Ce que la configuration sait* (les connecteurs et
leurs paramètres) se génère ; *ce qui est hors d'elle* (les comptes,
le réseau) s'écrit (D1122).

**5. Réglementation.** *Le registre complet* — par traitement, la
finalité et la base légale (écrites — D1122), les données et leur
confidentialité (calculées), les destinataires (les groupes, les
connecteurs sortants), les durées et l'anonymisation à l'échéance
(D696/D698), les transferts (le fournisseur du LLM) ; *les droits des
personnes* — comment l'application les sert (l'accès, la rectification,
l'effacement) ; *les mentions d'information* ; *la journalisation des
accès* (D43) ; au-delà, l'accessibilité et les obligations du secteur.

**6. Promotionnelle.** À faire naître : *la plaquette* — le nom, la
description, les modules (`title:`, `description:`), le modèle
d'ensemble en image, les écrans rendus, les personas et leurs scénarios
comme cas d'usage, « quoi de neuf » (les notes de version) ; *la
démonstration* — une instance d'essai et son jeu de données (D869) ;
*l'argumentaire du socle* — l'open source AGPL (D19), une instance par
client, les API, l'auto-documentation. Le ton et les textes sont écrits
(D1122) ; la structure et les visuels, générés. **Le mode public**
(D1150) : la page de présentation est construite par défaut et mise à
disposition sans aucun droit ; le concepteur peut rendre le projet
privé.

**7. Maintenance, risques, améliorations — l'analyse.** §23 (ses
contrôles, sa supervision, ses optimisations — ses opérations
s'expliquent au guide d'exploitation, 9), et *l'analyse des risques* : le dry-run d'une version (le risque de migration — D737),
les anomalies de la reprise, les validations en échec, les refus et les
pics (D43), les versions dépréciées encore appelées (D742), les
dépendances vulnérables (D924 — la veille hors moteur), la sauvegarde
et le PRA (D112–D114), les volumes et la performance (D985/D1012) ; *la
recherche d'améliorations* : les conseils (D45), le champ constant et
le domaine surdimensionné (D46/D48), les écrans jamais ouverts, la
complétude (§20), les demandes des utilisateurs (le lien vers le suivi
du projet — l'exemple de référence : « Création d'un ticket »).

**8. Le projet et le support** (D1133). *Le cycle de vie* — les
versions, leurs statuts et leurs passages (D340 : beta, production,
dépréciée, interdite ; D650 le Sunset ; D1123–D1124 la documentation
de chacune), les notes de version (D1112), ce qui change (§9) ; *le
dépôt du client* (D336) — où vit la configuration, comment elle se
versionne ; *signaler et demander* — une anomalie, une évolution, où et
comment (le lien vers le suivi du projet — l'exemple de référence :
« Création d'un ticket », « Suivi du projet », « Dépôt GIT ») ; *le
concepteur nommé* — celui qui a conçu l'application, le contact des
demandes d'évolution (D1153 — *ma proposition* : `author:` et
`contact:` dans `syncytium.yml`, en proposition) ; *le support* — qui
répond, dans quels délais ; l'assistance (§25) en est le pendant dans
l'application. La structure se génère (les versions,
les liens), les engagements s'écrivent (D1122).

**9. Le guide d'exploitation** (D1134). *Installer* — le moteur, le
storage, les connecteurs ; *configurer* — le `.env` et ses variables
(D321/D944), les environnements, le journal (D1091), le nettoyage
(D1073) ; *démarrer, arrêter, sauvegarder, restaurer* ; *superviser* —
le journal et ses niveaux, le tableau de bord, les alertes (D44), les
passages de la reprise ; *les opérations de maintenance* — la
promotion d'une version (D340), la copie d'un environnement (D1080),
la rotation du chiffrement (D1079), la relecture de la reprise (D943),
la restauration d'un enregistrement (D171) ; *dépanner* — les erreurs
connues et leur remède. §17 en est la maison ; ce que la configuration
déclare se génère, le reste s'écrit.

### 4. L'ordre — enrichir et valider ensemble

L'ordre tient compte des deux arbitrages du 06/10 — la huitième
documentation (D1133), le D.A.T. et le guide d'exploitation distincts
(D1134) — et est acté (D1135).

| Rang | Documentation | Ce qu'on y arbitre | Pourquoi là |
|---|---|---|---|
| 0 | *le socle de la génération* | §2, §3 (les lecteurs des neuf), §12, §13, §21 ; §11 renvoyé au domaine 7 | le cadre, vite |
| 1 | **Fonctionnelle** (1) | §6, §7, §16, §19, §22, §24, §25 (ses questions gardées), §14, §15 ; la générale, « mes droits » ; les neuf frottements du tiny | « d'abord fonctionnelle » ; le tiny la montre |
| 2 | **Technique — l'information** (2) | §4, §5, §8, §9 ; l'édition machine, le modèle physique, l'historique | tout en découle ; le tiny la montre |
| 3 | **Réglementation** (5) | §18 ; le registre complet, les droits des personnes | l'obligation de la TPE ; la matière est au modèle |
| 4 | **Le projet et le support** (8) | le cycle de vie, le dépôt, signaler et demander, le support | la matière est acquise (D340, D650, D1112, D1123) ; peu à arbitrer, et le cas 8 en aura besoin |
| 5 | **Développeur** (3) | §10 ; les hooks, l'extension, la syntaxe (le point 11) | les techniciens du cas 8 ; la forme attend le domaine 7 |
| 6 | **Le D.A.T.** (4) | le schéma des connexions, les environnements, le paramétrage externe | dépend des choix techniques (D1025) |
| 7 | **Le guide d'exploitation** (9) | §17 ; installer, configurer, superviser, les opérations | dépend des mêmes choix, et du D.A.T. |
| 8 | **Maintenance, risques, améliorations** (7) | §23 ; l'analyse des risques | dépend de la télémétrie et de l'instance |
| 9 | **Promotionnelle** (6) | la plaquette, la démonstration, l'argumentaire | réemploie les huit autres ; les textes sont à écrire |

Le document garde ses sections numérotées jusqu'à la fin des
arbitrages ; **le regroupement physique par documentation** viendra
avec la documentation structurée (D1021), quand les numéros n'auront
plus à servir de repères.

### 5. Le plan de travail détaillé (D1136 — validé le 06/10/2026)

Pour chaque rang de D1135 : **le périmètre** de la documentation à
fournir, **les sections** qui la portent déjà, **les étapes** — chacune
un arbitrage, donc une décision —, **la déclinaison** qui l'éprouve,
**les livrables** (ce que la documentation générée contiendra, et les
artefacts `docs/*.md` à mettre à jour), **les dépendances**. Les étapes
se prennent dans l'ordre ; une étape qui attend une dépendance se
consigne au principe et se finalise après elle. **Chaque rang remplit
la colonne de sa documentation dans la matrice composants ×
documentations** (§13, D1159), dans les artefacts des composants.

#### Rang 0 — le socle de la génération

- **Périmètre** : ce qui vaut pour les neuf — les lecteurs, le
  carburant, la méthode, la personnalisation, la diffusion, les
  formats.
- **Sections** : §1 (arbitré), §2, §3, §11, §12, §13, §21.
- **Étapes** :
  1. §3 — les lecteurs des neuf documentations : qui lit quoi, sous
     quels droits (le prospect et le dirigeant, le DPO, l'exploitant
     rejoignent la table) ;
  2. §2 — le carburant : la table validée, une colonne pour les
     fichiers complémentaires (D1122) et pour l'édition machine ;
  3. §13 — la méthode : la documentation attendue écrite à la main
     pour le tiny (fait), puis pour un module du cas 5 ; chaque
     frottement une décision ;
  4. les frottements transversaux du tiny : 6 (la langue de
     l'édition), 7 (le type dit en clair — [05-types.md](syncytium/02-modele/05-types.md)), 9
     (les chapitres de l'instance montrés vides au dépôt) ;
  5. §12 — `documentation.yml` : la liste de ses propriétés et sa place
     (l'environnement ou le projet) ;
  6. §21 — la diffusion : les canaux × les lecteurs ;
  7. §11 — les formats : le principe des trois éditions (lisible,
     imprimable, machine) ; la forme attend le domaine 7 (D1126).
- **Déclinaison** : le tiny.
- **Livrables** : §2, §3, §12, §13, §21 validés ;
  [configuration.md](syncytium/01-configuration/README.md) (`documentation.yml`) ;
  [05-types.md](syncytium/02-modele/05-types.md) (la forme en clair de chaque type).
- **Dépendances** : aucune, sauf §11.

#### Rang 1 — la fonctionnelle (documentation 1) — *clos le 11/10/2026, D1238*

*(Les sept sections acquises — §6 D1189, §7 D1192, §14 D1211, §15
D1217, §16 D1196, §20 D1221, §22 D1210 — ; §19 et §24 fondus dans §22
(D1187–D1188) ; §5 et §9 réglés par D1218 ; les compléments absorbés
(D1220) ; les déclinaisons validées (D1231, D1234) ; les neuf rubriques
des artefacts validées (D1235) ; le menu déclaré (D1237). Soixante-neuf
décisions, D1170–D1238.)*

- **Périmètre** : la générale (l'entreprise, l'application, les
  modules, le schéma directeur), par module et par écran (les
  descriptions, les enchaînements, les opérations — D1121), les
  masques, les scénarios par personas, les planches, le parcours
  guidé, le gabarit d'import, le dictionnaire par libellés, « mes
  droits », les notifications, les documents produits, la recherche ;
  l'assistance (§25 — ses questions gardées, D1133).
- **Sections** : §6, §7, §16, §19, §22, §24, §25, §14, §15, §5 (la vue
  d'ensemble), §9 (les notes).
- **Étapes** :
  1. les frottements du tiny 1, 2, 3, 5, 8 (l'identité et
     l'obligation, l'historique par défaut, le mono-poste, le registre
     vide, le nom nu) ;
  2. §6 — le plan de la fonctionnelle : la générale (en textes
     complémentaires), le module, l'écran ; l'édition par langue ;
  3. §7 — les masques : les trois lectures, le « ? » qui montre et qui
     mène à la page ;
  4. §16 — les enchaînements : les parcours du menu, les cycles
     d'états et leur diagramme, les automatismes ;
  5. §22 — les personas : où ils se déclarent, la part générée (les
     wizards — D1130, les droits) et la part écrite ;
  6. §24 — les planches : le gabarit, la planche dans l'application,
     la régénération à la version ;
  7. §19 — le parcours guidé : lu ou joué, sa parenté avec le wizard ;
  8. §14 — le gabarit d'import : les en-têtes (noms ou libellés), la
     ligne d'exemple, la procédure ;
  9. §15 — le dictionnaire par libellés : par version ou par module ;
  10. §5 et §9 — la vue d'ensemble aux libellés, les notes de version
      pour l'usager ;
  11. *(tombée, D1220 — les compléments sont absorbés par le plan de
      §6 : « mes droits » au chapitre 4, les notifications au chapitre
      3, les documents produits et la recherche au chapitre 2.)*
- **Déclinaison** : le tiny (les frottements soldés, D1170–D1182 ; la
  déclinaison réécrite sur le plan à sept chapitres le 11/10) ; **le
  véhicule** (cas 3) — les états, les enchaînements, la section du
  module (D1227–D1228), **les personas et une planche** (D1209) ; **la
  banque** (cas 4) — les trois langues, les opérations, la section du
  module (D1229–D1230), **les personas** (D1210) ;
  l'entrepôt n'est pas le lieu des personas (D1207 — il décrit une
  migration et l'alimentation d'un entrepôt).
- **Livrables — faits** : §6, §7, §14, §15, §16, §20, §22 acquis
  (§19 et §24 dedans) ; la rubrique « La documentation » dans les neuf
  artefacts (D1235) ; `usecases/01_tiny.md` réécrit sur le plan (D1231)
  ; `usecases/03_vehicule.md` et `usecases/04_banque.md` — les personas
  et la section du module (D1209–D1210, D1234) ; la configuration des
  personas, le premier `menu.yml` et le tableau de bord de la banque
  dans `examples/` (2bcc1da, D1230, D1237). *(Le plan d'origine disait
  :)* §6, §7, §14–§16, §19, §22, §24 validés ;
  [entity.md](syncytium/02-modele/02-entite.md), [les surfaces](syncytium/04-composants/06-surfaces.md) (le wizard
  comme scénario), [rights.md](syncytium/07-securite/README.md) (les personas et les
  groupes) ; `usecases/01_tiny.md` amendé ; une déclinaison dans
  `usecases/05_entrepot.md`.
- **Dépendances** : aucune.

#### Rang 2 — l'information, pour la BI et l'IA (documentation 2) — *clos le 16/10/2026, D1314*

- **Périmètre** : le modèle (en tables et en diagrammes), les règles,
  les données et leurs usages, les écarts entre versions, le
  dictionnaire par noms, l'édition lisible par la machine, le modèle
  physique, l'historique, la reprise.
- **Sections** : §4, §5, §8, §9, §15, §2.
- **Étapes** :
  1. §4 — le plan du dictionnaire de la donnée : **acquis le 13/10/2026
     (D1241–D1265)** — le périmètre, le titre, cinq parties dans
     l'ordre de l'auteur, les annexes ;
  2. §5 — le modèle de données : **acquis le 14/10/2026 (D1266–D1278)**
     — les quatre blocs arbitrés et rendus, les groupes de champs
     (D1273), le `title:`, la table d'entity.md ; deux contraintes
     Mermaid relevées pour le domaine 7 ;
  3. §9 — les écarts : **acquis le 14/10/2026 (D1281–D1283)** — ce
     qui touche la donnée, la chaîne beta → production, les dépréciées
     par les notes de version, une section par champ ;
  4. l'édition lisible par la machine : **acquis** — l'annexe A, la
     configuration dépliée, entière, les clés `*` retirées (D1245,
     D1247, D1250) ;
  5. §8 — les données : **acquis le 14/10/2026 (D1287–D1288)** — les
     indicateurs par type et par entité, les valeurs par fréquence, le
     seuil en réglage (en proposition) ;
  6. le modèle physique : **acquis le 15/10/2026 (D1292–D1300)** — le
     storage refondé (D1294–D1297), le format pivot (D1298),
     `describe(model)` et `get_instance()` (D1299), les index, les
     partitions ; le contenu dans [connectors.md](syncytium/05-connecteurs/README.md) ;
  7. les règles, l'historique, les volumes : **placés** (D1254, D1257,
     D1265) — le contenu avec les étapes 3 et 5 ;
  8. la reprise des données : **acquis le 15/10/2026 (D1302)** — le
     chapitre 4.1 en six sections, le contenu dans
     [le module `_migration`](syncytium/10-administration/09-migration.md) ;
  9. le contrat du hook de type : **acquis le 15/10/2026 (D1301)** —
     les cinq livraisons (la forme en clair, la déclinaison, les
     indicateurs, l'exemple, le marquage), dans [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks) et
     [05-types.md](syncytium/02-modele/05-types.md) ;
  10. la lisibilité de l'index 5.1 (D1263) — à la déclinaison ;
  11. la colonne 2 de la matrice (§13) dans les artefacts : **acquise
     le 15/10/2026 (D1303)**.
- **Déclinaison** : **faite** — le tiny (usecases/01_tiny.md, et la
  documentation d'exemple `usecases/01_tiny_dictionnaire.md`) ;
  l'entrepôt (usecases/05_entrepot.md — les évolutions, les groupes,
  les profils, la hiérarchie au stockage, la reprise, l'index mesuré) ;
  les points arbitrés D1304–D1313.
- **Livrables** : **acquis** — §4, §5, §8, §9 ; [entity.md](syncytium/02-modele/02-entite.md)
  (la correspondance, les groupes, `partition:`), [05-types.md](syncytium/02-modele/05-types.md)
  (la facette du type, la déclinaison), [connectors.md](syncytium/05-connecteurs/README.md)
  (le storage refondé, `describe(model)`, les index, les partitions),
  [telemetry.md](telemetry.md) (les indicateurs),
  [le module `_migration`](syncytium/10-administration/09-migration.md) (le chapitre 4.1), [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks)
  (le contrat du hook de type), [configuration.md](syncytium/01-configuration/README.md)
  (les groupes, les réglages), [rights.md](syncytium/07-securite/README.md),
  [l'administration et l'exploitation](syncytium/10-administration/README.md), [les composants](syncytium/04-composants/README.md),
  [la migration](syncytium/08-migration/README.md), le glossaire ; la colonne 2 de la matrice
  (D1303) ; les groupes de champs dans la configuration du cas 5.
  **Ouvert au-delà du rang** : les colonnes du socle (D1305).
- **Dépendances** : la forme des diagrammes et de l'édition machine
  au domaine 7 ; les indicateurs à l'instance.

#### Rang 3 — la réglementation (documentation 5) — *clos le 20/10/2026, D1346*

- **Périmètre** : le registre des traitements, les droits des
  personnes, les mentions d'information, la journalisation des accès,
  la sécurité de l'instance ; au-delà du RGPD, l'accessibilité et les
  obligations du secteur.
- **Sections** : §18.
- **Étapes** :
  1. ce qu'est un traitement et ce que le registre calcule : **acquis
     le 19/10/2026 (D1317–D1321, D1329)** — une opération ou une suite
     impliquant un champ `rgpd:`, l'entité le stockage, le module le
     périmètre, groupé par module ;
  2. ce qui s'écrit : **acquis le 19/10/2026 (D1322–D1328)** — le bloc
     `rgpd:` à quatre niveaux (`controller`, `legal`, `purpose`), la
     rétention au nettoyage, l'échéance à l'anonymisation, `countries:`
     au connecteur ;
  3. les droits des personnes : **acquis le 19/10/2026 (D1330–D1333)**
     — le chapitre par module, `rgpd.extract(identity)` depuis
     l'identité civile, `rgpd.anonymize`, la limitation par l'état, le
     contact et le DPO ;
  4. les mentions d'information et la journalisation des accès :
     **acquis le 19/10/2026 (D1335–D1336)** — `rgpd.notice` générée,
     ancrée par le concepteur, le manque notifié ; les deux chapitres ;
  5. la cinquième élargie à la sécurité : **acquis le 19/10/2026
     (D1337–D1338)** — le chapitre de la sécurité, une section par
     principe en trois paragraphes ;
  6. l'accessibilité des écrans générés et les obligations du secteur :
     **acquis le 19/10/2026 (D1339–D1342)** — le RGAA testé à
     l'ingestion, `accessibility:` et `regulation:`.
- **Déclinaison** : **faite** (D1344) — le tiny (aucun traitement), la
  banque (le mono-poste sans marquage), l'entrepôt (le registre complet,
  ses blocs `rgpd:` écrits dans la configuration).
- **Livrables** : §18 acquis (D1317–D1344) ; [security.md](syncytium/07-securite/README.md)
  (la rubrique « La documentation », le registre, le chapitre de la
  sécurité), [rights.md](syncytium/07-securite/README.md) ; la colonne 5 de la matrice dans
  les dix artefacts et la matrice d'ensemble.
- **Dépendances** : aucune pour le registre ; l'instance pour les
  accès journalisés.

#### Rang 4 — le projet et le support (documentation 8) — *clos le 22/10/2026, D1383*

- **Périmètre** : le cycle de vie des versions, les notes et ce qui
  change, le dépôt du client, signaler et demander, le support.
- **Sections** : §9 ; §26 (créée le 20/10/2026).
- **Étapes** :
  1. la page des versions : les statuts, les passages, les Sunsets
     (D340/D650), la documentation de chacune (D1123–D1124) : **acquis
     le 20/10/2026 (D1347–D1355)** — le Sunset lu comme l'état (D742),
     les dates lues à l'instance (D1350), les ressources, les droits
     d'auteur et les auteurs (D1349/D1352/D1354), `copyright:` et
     `authors:` (D1355) ;
  2. le dépôt du client (D336) et la version du format (D1083) : ce
     que la documentation en dit : **acquis le 21/10/2026 (D1356–D1362)**
     — aucune clé, l'adresse lue depuis le dossier si elle est publique,
     le versionnement calculé, `syncytium init`, le core nommé par `from:` (D1360–D1361) ;
  3. signaler et demander : les liens vers le suivi du projet, où ils
     se déclarent (une clé `support:` ? `documentation.yml` ?) : **acquis
     le 21/10/2026 (D1363–D1374)** — portés par l'application, le module
     `_assistance`, les tickets (anomalie, évolution, question), les
     trois groupes de la surface, le « ? », la réponse publiée à la
     clôture ; §25 fondu ;
  4. le support : qui répond, les engagements — écrits ; l'assistance
     (§25) en pendant : **acquis le 22/10/2026 (D1375–D1381)** — un texte
     écrit sans engagement, la langue du ticket, la table « qui répond à
     quoi », les indicateurs par type et par statut, les tickets dans
     l'application seulement.
- **Déclinaison** : **l'entrepôt** (la 1.0.0.0 en production, la
  1.0.0.1 en beta) — **faite** (D1382 — les clés écrites dans la
  configuration ; [usecases/05_entrepot.md](../usecases/05_entrepot.md)).
- **Livrables** : une section « Le projet et le support » (§26, les
  quatre chapitres acquis) ; [configuration.md](syncytium/01-configuration/README.md),
  [les composants](syncytium/04-composants/08-documentation.md) ; la colonne 8 de la matrice dans les
  onze artefacts et la matrice d'ensemble (D1383).
- **Dépendances** : aucune.

#### Rang 5 — le développeur (documentation 3) — *clos le 24/10/2026, D1425*

- **Périmètre** : le contrat d'API par version, l'extension par les
  hooks et les composants, l'enrichissement par la configuration, les
  formats d'échange.
- **Sections** : §10, §4 (chapitres 7–9), §14.
- **Étapes** :
  1. §10 — le contrat d'API : par entité, les opérations (D22, D24),
     les champs exposés (D20), l'authentification (D28), l'épinglage
     (D98), les erreurs (D94), les exemples : **acquis le 24/10/2026
     (D1393–D1402)** — chaque version publiée, le contrat aux seuls
     droits du compte, le chapitre en tête, la console interactive, les
     écarts, les trois lieux ;
  2. étendre : les quatre familles de hooks — écrire un hook, son md
     (D778), `describe()`, la librairie d'exploration, le hook
     d'interface listé (D918) ; les types et composants personnalisés :
     **acquis le 24/10/2026 (D1403–D1409)** — la description par md et
     par langue, l'inventaire du concepteur, les types et composants, la
     référence du core nommé, la skill en deux couches ;
  3. enrichir : la documentation de référence de Syncytium dans celle
     de l'application (le point 11) — embarquée ou liée : **acquis le
     24/10/2026 (D1410–D1411)** — la référence embarquée entière, le
     produit lié à la version du core, la skill du core et son
     complément ;
  4. les formats d'échange : le gabarit CSV côté technique, les
     webhooks : **acquis le 24/10/2026 (D1412–D1423)** — le CSV pivot et
     le classeur, le gabarit par les noms et les deux en-têtes, les
     webhooks entrants par la route versionnée et les codes 200/426/410/404,
     les sortants avec la clé d'émission, l'état et la trace.
- **Déclinaison** : le tiny (les exemples d'appel) ; **la banque** (ses
  hooks) — **faite** (D1424 — les md par langue écrits dans la banque ;
  [usecases/01_tiny.md](../usecases/01_tiny.md),
  [usecases/04_banque.md](../usecases/04_banque.md)).
- **Livrables** : §10 validé ; [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks),
  [connectors.md](syncytium/05-connecteurs/README.md) ; le sort de `docs/` dans
  l'application ; la colonne 3 de la matrice dans les onze artefacts et
  la matrice d'ensemble (D1425).
- **Dépendances** : la forme du contrat d'API au domaine 7.

#### Rang 6 — le D.A.T. (documentation 4) — *clos le 24/10/2026, D1435*

- **Périmètre** : les inter-connexions de l'application avec son
  environnement et le paramétrage externe indispensable (D1134).
- **Sections** : §4 (chapitres 1 et 11) ; §28 (créée le 24/10/2026).
- **Étapes** :
  1. le schéma des connexions, calculé : l'instance, le storage,
     l'authentification, le SMTP, les bases d'origine, les webhooks et
     API tierces, le LLM, les postes informatiques : **acquis le 24/10/2026 (D1426)**
     — par environnement, les silhouettes par le moteur, le réseau en
     texte porté par la description de l'environnement ;
  2. les environnements et leur rôle (D339, D112–D114), les flux et
     les ports : **acquis le 24/10/2026 (D1427)** — la table, les
     relations calculées, les flux et les ports, `listen:` par le `.env` ;
  3. le paramétrage externe : les variables `${…}` que la
     configuration référence (calculables), les comptes chez les
     tiers, les certificats (D919), le DNS, le pare-feu (écrits) :
     **acquis le 24/10/2026 (D1428)** — la liste des variables exposée
     dans la limite des confidentialités, le fichier au déploiement ;
  4. le dimensionnement (D15), les dépendances (D924) : **acquis le
     24/10/2026 (D1430)** — la référence écrite, l'instance calculée,
     les dépendances du core et des hooks ; la veille des CVE par la
     voie b (D1431).
- **Déclinaison** : **l'entrepôt** (production et staging, trois
  storages, `azure_ad`, `smtp`, la base Cegid) — **faite** (D1434 — le texte du réseau et
  `listen:` écrits dans la configuration ;
  [usecases/05_entrepot.md](../usecases/05_entrepot.md)).
- **Livrables** : une section « Le D.A.T. » (§28, les quatre chapitres
  acquis) ; [connectors.md](syncytium/05-connecteurs/README.md), [security.md](syncytium/07-securite/README.md),
  [l'administration et l'exploitation](syncytium/10-administration/README.md), [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks),
  [configuration.md](syncytium/01-configuration/README.md) ; la colonne 4 de la matrice dans
  les onze artefacts et la matrice d'ensemble (D1435).
- **Dépendances** : les choix techniques (D1025).

#### Rang 7 — le guide d'exploitation (documentation 9) — *clos le 25/10/2026, D1477*

- **Périmètre** : installer, configurer, démarrer et arrêter,
  sauvegarder et restaurer, superviser, les opérations de maintenance,
  dépanner (D1134).
- **Sections** : §17, §23 (ses opérations).
- **Étapes** :
  1. ce que la configuration et [l'administration et l'exploitation](syncytium/10-administration/README.md)
     génèrent (les environnements, les connecteurs, le journal, le
     nettoyage, les opérations périodiques, les commandes) et ce qui
     s'écrit : **acquis le 25/10/2026 (D1447–D1448, D1450)** — les trois
     matières, le chapitre « installer » porté par l'instance,
     `syncytium init` la ligne unique ;
  2. les procédures : la promotion (D340), la copie (D1080), la
     rotation (D1079), la relecture (D943), la restauration (D171), la
     sauvegarde : **acquis le 25/10/2026 (D1449–D1450)** — treize fiches
     sur un plan unique, la synchronisation entre instances et la
     vérification d'une sauvegarde comprises ;
  3. la supervision quotidienne : le journal, le tableau de bord, les
     alertes (D44), les passages de la reprise : **acquis le 25/10/2026
     (D1451–D1454)** — le tableau de bord en accueil et son rappel, la
     disponibilité et la charge en priorité 1, les CVE, les alertes, le
     journal, les passages, la supervision externe et les journaux
     connectés ;
  4. le dépannage : les erreurs connues et leur remède : **acquis le
     25/10/2026 (D1455–D1464)** — le catalogue dans la langue technique
     de l'instance, les traces codifiées et leur arbre, les familles,
     l'arbre de décision schématique, les contacts au crédit, le md des
     erreurs du hook, le mode safe en dernier recours.
- **Déclinaison** : **l'entrepôt** — **validée le 25/10/2026 (D1476)**
  ([usecases/05_entrepot.md](../usecases/05_entrepot.md)) : les
  dix-neuf variables décrites, les opérations périodiques, treize fiches
  dont trois « non disponibles », la veille des CVE « non disponible »,
  le dépannage en français, le mode safe inaccessible ; `backup:`,
  `security_advisories:` et le texte d'exploitation non écrits — « Il
  n'est pas nécessaire de les compléter ».
- **Livrables** : §17 validé (les quatre chapitres acquis) ;
  [l'administration et l'exploitation](syncytium/10-administration/README.md), [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks) ; la
  colonne 9 de la matrice dans les onze artefacts et la matrice
  d'ensemble (validée le 25/10/2026, D1477).
- **Dépendances** : les choix techniques (D1025), le D.A.T.

#### Rang 8 — la maintenance, les risques, les améliorations (documentation 7) — *clos le 25/10/2026, D1496*

- **Périmètre** : l'analyse — la supervision des usages, les
  contrôles, les optimisations, les risques, la recherche
  d'améliorations, la complétude de la documentation.
- **Sections** : §23, §8, §20, §9.
- **Étapes** :
  1. §20 — la complétude : le rapport, le seuil, l'avertissement à
     l'ingestion — **calculable dès maintenant** sur les quatre
     exemples : **acquis le 25/10/2026 (D1478–D1488)** — l'inventaire
     consolidé, la forme du rapport, l'ingestion, `tools/completeness.py`
     et les cinq cas mesurés ;
  2. §23 — la supervision des usages : les indicateurs retenus (les
     plus fréquents, les moins utilisés, les non utilisés), les canaux
     (D44), la part de chaque lecteur, la périodicité : **acquis le
     25/10/2026 (D1489)** — un indicateur par type de composant, trois
     lieux sans notification nouvelle, l'usage de ce qu'on voit, la
     période au choix, aucun seuil absolu ;
  3. l'analyse des risques : le dry-run (D737), les anomalies de la
     reprise, les validations en échec, les refus et les pics (D43),
     les dépréciées appelées (D742), les dépendances (D924), le PRA,
     les volumes (D985/D1012) : **acquis le 25/10/2026 (D1490)** — un
     fait mesuré en regard d'un choix, six familles, le renvoi, le dépôt
     et l'instance, les lecteurs ;
  4. la recherche d'améliorations : les conseils (D45), le retrait et
     le resserrement (D46/D48), les écrans jamais ouverts, les
     demandes, les questions sans réponse (§25) : **acquis le
     25/10/2026 (D1491–D1495)** — une proposition datée qui vit avec le
     fait, quatre familles, trois lieux, servie à `administrator`.
- **Déclinaison** : **la complétude des cinq cas, faite le 25/10/2026**
  (D1488 — dans la maison de chaque cas) ; **l'entrepôt pour le reste,
  validé le 25/10/2026 (D1496)**
  ([usecases/05_entrepot.md](../usecases/05_entrepot.md)) : les risques
  visibles au dépôt, et l'image à l'instance.
- **Livrables** : §20 et §23 validés (D1478–D1495) ; §8 inchangé ;
  [telemetry.md](telemetry.md) ; la colonne 7 de la matrice dans les onze
  artefacts et la matrice d'ensemble (validée le 25/10/2026, D1496).
- **Dépendances** : la télémétrie et l'instance, sauf §20.

#### Rang 9 — la promotionnelle (documentation 6) — *clos le 25/10/2026, D1514*

- **Périmètre** : **deux niveaux** (D1497) — la promotionnelle de
  l'application, pour faire adhérer la direction, les responsables
  métier et les collaborateurs : la plaquette, la démonstration ; la
  promotionnelle de Syncytium — les avantages, la facilité, les
  inconvénients, le choix de la plateforme et l'ouverture vers d'autres
  usages : l'argumentaire du socle, **le module de présentation de
  l'outil**, servi par l'instance de Syncytium seul, qui est son propre
  site vitrine (D1447–D1448).
- **Sections** : §30, créée le 25/10/2026.
- **Étapes** :
  1. la plaquette : la structure générée (le nom, la description, les
     modules, le modèle d'ensemble, les écrans rendus, les personas et
     leurs scénarios, « quoi de neuf »), les textes écrits : **acquis le
     25/10/2026 (D1497–D1498)** — l'adhésion à l'intérieur, « pour vous »
     par persona, `visibility:` tranchée, trois canaux ;
  2. la démonstration : l'instance d'essai, le jeu de données (D869) :
     **acquis le 25/10/2026 (D1503–D1505)** — une sandbox aux connecteurs
     mockés sur un sqlite, `dataset:` en CSV par entité, le parcours par
     les personas, la recharge ;
  3. l'argumentaire du socle : l'open source (D19), une instance par
     client, les API, l'auto-documentation — la part de Syncytium :
     **acquis le 25/10/2026 (D1506–D1509)** — la plaquette de Syncytium,
     le module de présentation, la démonstration par l'IA sur un
     storage `memory`, quatre parties écrites dont les inconvénients.
- **Déclinaison** : **l'entrepôt déclare `promotional: false`**
  (D1514) — un miroir interne de l'ERP, sans promotionnelle ; la
  plaquette esquissée n'a plus d'intérêt
  ([usecases/05_entrepot.md](../usecases/05_entrepot.md)) ; le cas 8 le
  jour venu.
- **Livrables** : §30, les trois étapes acquises ; la colonne 6 de la
  matrice dans les onze artefacts et la matrice d'ensemble (écrite le
  25/10/2026, validée — D1514).
- **Dépendances** : les huit autres ; le jeu de données (D869).

#### Rang 10 — Syncytium lui-même, et `docs/` consultable sur GitHub (D1316) — *en cours depuis le 25/10/2026 ; la nature précisée, D1515 ; l'arborescence acquise, D1520*

« Prévois un rang dans le plan de la documentation pour documenter
Syncytium et reprendre toute la documentation docs/ rédigée en la
rendant consultable dans le projet Github » (l'auteur, le 19/10/2026).

- **La nature du rang** (D1515, le 25/10/2026) : **« réorganiser,
  classifier et nettoyer la documentation existante dans docs\ »** ;
  **lisible dans GitHub** — « pas de raw - au besoin découpé la doc en
  sous-section » — ; **embarquée avec le projet Syncytium déployé**
  (D1348, D1447 — l'application vide avec la documentation incluse,
  le site vitrine de lui-même, D1448).
- **Cinq parties** (D1515) :
  1. **le plan détaillé**, « avec une arborescence propre et lisible » —
     « Ne pas mettre tous les fichiers dans le même dossier ; Proposer un
     dossier par chapitre ; Proposer à l'intérieur d'un dossier des
     sous-dossiers par sous-chapitre » ;
  2. **l'histoire du projet** — « les échanges, les décisions, les
     solutions retenues » ; « un résumé est nécessaire pour marquer le
     cheminement de la réflexion » ; « Pour appuyer ce cheminement, les
     ADR sont à structurer » (D1392 — la voie b : un fichier par
     décision, canonique, l'index généré, la conversion scriptée et
     vérifiée, les mots et la numérotation à l'identique ; CLAUDE.md et
     le tableau de bord adaptés) ; **les décisions catégorisées par
     famille** (D1516 : « Vu le nombre de décisions, peut-être serait-il
     intéressant de les catégoriser par famille ? » — *ma lecture* : la
     famille, un champ de l'ADR et un sous-dossier ; les thèmes des
     artefacts comme familles ; une famille principale par décision ;
     la classification scriptée puis relue ; le résumé famille par
     famille) ;
  3. **le projet Syncytium** — « nous décrivons ce qui est, pas ce qui a
     été » ; « L'organisation recommandée de la configuration » ; « les
     artefacts de Syncytium appuyés par des exemples » ; « didactique,
     lisible et concise autant que possible sans oublier de présenter
     toutes les options que nous avons vues » ;
  4. **les cas d'usage** — « Pour chaque cas d'usage, le contenu du
     fichier yaml et une description de chaque partie appuyée par le
     besoin que nous avons formulé + les résultats qui en découlent
     (notamment les documents générés) » ;
  5. **les études comparatives** — « Pour le moment, nous en avons une ;
     Tu feras une mise à jour de cette étude à ma demande ».
- **L'ordre des parties** *(ma lecture, proposée le 26/10/2026 après
  D1520 ; amendée par D1521 — l'audit)* : la partie 1 d'abord, acquise
  (D1520), son README écrit avec l'arborescence vide et tenu à jour à
  chaque partie ; **le calcul** — le graphe des amendements et la
  classification par famille, par script depuis la table (D1521) ; puis
  la partie 3, Syncytium, la matière la plus stable, **chaque chapitre
  audité avant d'être déplacé** ; la partie 4, les cinq cas ; la partie
  0, la présentation, qui renvoie aux chapitres des parties 3 et 4 et ne
  peut s'écrire avant eux, avec le README de la racine ; la partie 2,
  l'histoire — les fichiers ADR, le journal, le narratif —, en dernier ;
  la partie 5 à la demande. À chaque partie, le déplacement scripté et
  vérifié par comparaison, les renvois réécrits, le traceur et la
  complétude relancés, le rendu vérifié sur GitHub, une PR vers
  `develop`.
- **L'audit avant le déplacement** (D1521, le 26/10/2026) : « n'y a-t-il
  pas un risque que tu embarques dans la documentation des points que
  nous avions validé, amendé ou annulé ? » — « Je retiens l'audit : le
  graphe des amendements et la classification par famille calculés dès
  maintenant depuis la table, chaque chapitre audité avant d'être
  déplacé, les écarts soumis à mon arbitrage ; les fichiers ADR restent à
  la fin. » L'outil `tools/decisions.py` : le statut et les liens de
  chaque décision (D1392), sa famille (D1516), et pour un chapitre la
  liste à confronter — les décisions de sa famille amendées ou
  remplacées, celles que l'artefact ne cite pas. Ce que l'audit
  n'attrape pas — une phrase qui ne fut jamais une décision — reste à
  la relecture, ciblée par la liste des décisions de chaque README.
  *L'outil écrit le 26/10/2026* : la table lue ligne à ligne, la
  parenthèse de tête donne les liens (amende, précise, remplace, clôt),
  l'artefact cité donne la famille, à défaut les mots du titre ; le
  statut en découle. Le premier audit, la famille `documentation` : 267
  décisions, 23 amendées ou remplacées, 23 que documentation.md ne cite
  pas, 20 marques « en proposition ».
- **L'inventaire du 25/10/2026** (l'ancienne étape 1) : seize
  artefacts et le registre — le registre à 25 627 lignes, 2,7 Mo, que
  GitHub ne rend plus en Markdown ; documentation.md 4 537 lignes,
  composants.md 3 102 ; les marques « en proposition » — 37 dans
  composants.md, 19 dans documentation.md, quelques-unes ailleurs ;
  quatre blocs Mermaid, tous dans documentation.md, rendus nativement
  par GitHub ; l'étude comparative du 18/07, dix-septième fichier.
  Trois questions posées : solder ou signaler les marques « en
  proposition » ; l'étude comparative, annexe ou document d'époque ; un
  sommaire d'entrée qui dit l'état de chaque fichier.
- **L'arborescence** *(acquise le 26/10/2026, D1520 — amendée par D1518,
  les cinq cas, et D1519, la première page)* : six racines ;
  un `README.md` dans chaque dossier, l'entrée que GitHub affiche et que
  l'application embarquée ouvre ; un chapitre par dossier, un
  sous-chapitre par fichier ou par sous-dossier quand il porte plusieurs
  fichiers, ce qui est petit reste un fichier ; aucun document au-delà
  d'un millier de lignes, découpé à ses sous-titres ; les noms en
  français, minuscules, sans accent, au tiret, numérotés où l'ordre
  compte ; les renvois relatifs, jamais une adresse brute. `examples/`
  et `tools/` restent à la racine ; `usecases/` est absorbé.

  ```text
  docs/
  ├── README.md              partie 1 : le plan, l'arborescence, l'état de chaque document
  ├── presentation/          partie 0 : le tiny déplié clé par clé, le menu déployé (D1519)
  ├── histoire/              partie 2 : ce qui a été
  │   ├── README.md          le résumé du cheminement, juin → octobre 2026
  │   ├── decisions/         les ADR (D1392) : <famille>/Dnnnn.md (D1516), l'index généré
  │   ├── questions.md       Q1–Qnn (conception.md §10)
  │   ├── journal/           un fichier par mois (conception.md §11)
  │   ├── conception/        le narratif (conception.md §1.2, §3–§8), découpé
  │   └── chantier-documentation.md   le contexte et les dix rangs (documentation.md, partie 5)
  ├── syncytium/             partie 3 : ce qui est
  │   ├── README.md          Syncytium, les dix piliers, l'organisation recommandée
  │   ├── glossaire.md
  │   ├── 01-configuration/  README, mecanismes.md, arbre.md, defauts.md
  │   ├── 02-modele/         entite.md, types.md
  │   ├── 03-langage/        README, ecriture.md, collections.md, fonctions.md
  │   ├── 04-composants/     README, feuilles.md, actes.md, graphiques.md, surfaces.md
  │   ├── 05-hooks/          README, familles.md, regles.md
  │   ├── 06-connecteurs/    README, familles.md, contrats.md, migration.md
  │   ├── 07-securite/       securite.md, droits.md
  │   ├── 08-reprise/        mapping.md, migration.md
  │   ├── 09-administration/ administration.md, telemetrie.md
  │   ├── 11-documentation/  README (principe, lecteurs, méthode, matrice), un fichier par documentation
  │   └── outils.md          tools/orphans.py, tools/completeness.py
  ├── cas-d-usage/           partie 4 : les cinq cas (D1518)
  │   ├── README.md
  │   └── 01_tiny/ … 05_entrepot/   README, configuration.md, manques.md, documents/
  └── etudes/                partie 5
      ├── README.md
      └── comparative-2026-07-18.md
  ```

  Les lectures, confirmées (D1520) : les piliers (§1.1) dans ce qui est, la
  démarche, le narratif, les questions et le journal dans l'histoire ;
  `conception.md` cesse d'exister comme fichier, une décision nouvelle
  devient un fichier de `decisions/` et une entrée du journal du mois,
  CLAUDE.md réécrit alors (D1392), la table canonique jusqu'à la partie
  2 ; les marques « en proposition » soldées au déplacement de chaque
  chapitre de ce qui est, intactes dans l'histoire ; l'étude, un
  document d'époque daté, une mise à jour à la demande donne un nouveau
  fichier daté.
- **Les cinq cas** (D1518, le 26/10/2026) : « Dans les cas d'usage, nous
  nous limiterons aux 5 vus. Tu peux supprimer les 3 autres. » — les
  maisons des cas 6, 7 et 8 supprimées.
- **La première page** (D1519, le 26/10/2026) : « Dans le README de
  départ, je mettrai bien la configuration du tiny. Puis, je
  l'utiliserai pour déployer le menu de la documentation. Mon idée est
  d'attirer le chaland dès la première page. » — « Serait-il préférable
  d'ouvrir sur le tiny ou créer une rubrique présentation générale
  (overview) qui exploite le potentiel du tiny ? » — « Je retiens ta
  proposition : le README ouvre sur le tiny en accroche courte, et une
  rubrique présentation l'exploite et déploie le menu. » Le README de la
  racine du dépôt, la page que GitHub montre d'abord : les vingt-six
  lignes du tiny, une phrase, le renvoi ; `docs/presentation/`, la
  partie 0 : le tiny déplié clé par clé, chaque étape renvoyant à son
  chapitre, ce que le tiny ne montre pas à la suite, l'argumentaire du
  socle (D1506) dans le dépôt ; `docs/README.md`, le plan.
- **Étapes** *(l'ordre de D1520–D1521)* :
  1. la partie 1, l'arborescence de `docs/` — six racines, un README par
     dossier, un chapitre par dossier, les cinq lectures : **acquis le
     26/10/2026 (D1520 ; D1518 les cinq cas, D1519 la première page)** ;
  2. le calcul — le graphe des amendements et la classification par
     famille depuis la table, `tools/decisions.py` (D1521) : **en cours**
     — l'outil écrit le 26/10/2026 (le résumé, `--familles`, `--audit
     <famille>`, `--decision Dn`, `--json`) ; 1 524 décisions, 1 873
     liens, 202 amendées, 18 remplacées ; la classification à relire —
     le 28/10 : 348 par l'artefact cité, 305 par la section citée, 849
     par les mots, 13 par la plage du domaine, 10 par défaut ; une
     famille `api` ajoutée : **acquis le 28/10/2026 (D1526)** — les
     treize familles, la relecture famille par famille à l'audit de
     chaque chapitre ; la première relecture, la configuration, le
     29/10/2026 (D1540 — vingt reclassements) ;
  3. la partie 3, Syncytium — chaque chapitre audité, ses marques
     soldées, puis déplacé et découpé, puis réécrit, didactique et en
     phrases courtes (D1542–D1543) ; le README de `docs/` ouvert et
     tenu à jour ; une PR : **en cours** depuis le 28/10/2026 (D1527 — le
     chapitre 1, la configuration ; la table des quinze chapitres dans
     `docs/README.md`, lue par le tableau de bord) ; les illustrations
     schématiques en Mermaid (D1835, D1837) — une passe sur les chapitres
     1 à 6 après le chapitre 7, avant le chapitre 8 (D1838) ;
  4. la partie 4, les cinq cas d'usage — les maisons, le yaml partie par
     partie, les documents générés ; une PR ;
  5. la partie 0, la présentation — le tiny déplié clé par clé, le menu
     déployé, le README de la racine en accroche (D1519) ; une PR ;
  6. la partie 2, l'histoire — les fichiers ADR par famille et l'index
     (D1392, D1516), le journal par mois, le narratif découpé, le résumé
     du cheminement, CLAUDE.md réécrit ; une PR ;
  7. la partie 5, les études — le document d'époque daté ; la mise à jour
     à la demande ;
  8. le nettoyage (D1548) — alléger le texte de la documentation des
     références aux décisions, pour ne pas noyer les futurs utilisateurs ;
     *ma lecture* : après les ADR, les « (Dnnnn) » de la prose effacés ou
     devenus des liens discrets, la liste exhaustive au README de chaque
     chapitre ; une PR.
- **Déclinaison** : le dépôt lui-même.
- **Livrables** : `docs/` réorganisé, consultable sur GitHub, embarqué ;
  le README de la racine réécrit en accroche (D1519) ; `tools/decisions.py`
  (D1521) ;
  `docs/decisions/` et son index (D1392) ; la PR vers `develop`.
- **Dépendances** : les neuf autres rangs — le rang 10 les clôt.

#### Après le rang 10 — la documentation à l'implémentation (D1661)

« Lors de l'implémentation, une mise à jour de la documentation sera à
réaliser en incluant dans chaque item : la configuration, la traduction
technique dans l'interface avec le choix technique de l'implémentation
et une représentation graphique du résultat » (l'auteur, le 01/11/2026).
Trois volets par item, donc : la configuration, telle que les chapitres
la décrivent ; sa traduction technique dans l'interface, avec le choix
d'implémentation retenu ; une représentation graphique du résultat. Ce
rang attend le domaine 7, l'architecture technique, et s'exécute au
domaine 8. Les illustrations schématiques des chapitres (D1835) sont
provisoires : « il faudra revenir sur la documentation pour illustrer par
le rendu réel les différentes parties » (D1836, le 08/11/2026).

## 1. Le principe — trois documentations, trois sources, une seule version

**« La description et l'autogénération de la documentation sont un
des piliers du projet »** (D810). Le méta-schéma et la configuration
construisent en automatique, autant que possible (D333) :

1. **une documentation technique** — ce que l'application est : son
   modèle, ses règles, ses droits, ses connecteurs, ses hooks, ses
   dépendances, ses versions ;
2. **les masques d'explication** (D209) — l'aide en ligne tissée dans
   l'application : la description de la surface et celles des champs
   affichés, à la première consultation ou sur sollicitation ;
3. **une documentation fonctionnelle** — ce que l'application fait,
   pour celui qui s'en sert : **elle exploite les descriptions, les
   enchaînements et les opérations** (D1121) ; **une partie en est
   intégrée à l'expérience utilisateur** — les masques en sont la
   forme première.

Elle a **trois sources** (D1122) :

1. **les fichiers de configuration** — le modèle, dont le moteur
   déduit la base de la documentation sans qu'on l'écrive (les types et
   leurs facettes, les validations, les droits, le modèle de données en
   diagrammes — D1119, les écarts entre versions — D1112, le registre
   des traitements — D698, les dépendances — D924), et **les items qui
   complètent ce que le modèle ne dit pas** : `title:`, `hint:`,
   `description:`, `placeholder:`, les notes de version (D810,
   D124/D258/D840, D1112, D1120) ;
2. **les fichiers complémentaires** que la configuration référence
   (D767/D956) — une image, une description longue, des explications :
   le md du fonctionnement d'un hook (D778), les ressources (D346) ;
3. **les données de l'instance** (D334) — l'usage ou le non-usage des
   valeurs et des plages, la télémétrie (D38–D51, la diversité
   D46/D48) : **le modèle dit ce qui est permis, la base dit ce qui est
   fait**.

La documentation rédigée du projet Syncytium — les artefacts de
`docs/` — n'est pas une source de la documentation de l'application ;
ce que D645 lui demandait d'en porter (« la documentation technique de
Syncytium ») reste à placer (§29).

Et une règle qui les tient ensemble : **chaque version active porte sa
documentation** (D1123 — D645/D810) ; *la version documentée est
exactement la version servie*. **Les versions actives sont celles de
`beta/` et de `production/`** (D1124) ; **une version dépréciée n'a plus
de documentation** : la sienne dit qu'elle n'est plus disponible et
**renvoie à la liste des versions disponibles, présentée par leurs
notes de version**. **Par défaut, la documentation disponible est celle
de la version la plus élevée** ; chaque version décrit l'état à cette
version, et **les éléments antérieurs peuvent s'y ajouter en
annotation** (les écarts, §9). Rien à rédiger à part, rien à oublier :
elle vit avec le modèle et ne se périme jamais (D333). **Par défaut,
sans configuration** (D1090) : `documentation.yml` ne vient que pour la
personnaliser.

**Ce que la documentation comprend** (D1125 — « les principes posent
les types de documentation et les points ci-dessus ») : outre les trois
documentations et le modèle de données en diagrammes (§5), dix pièces,
chacune détaillée dans sa section — **l'export et l'import** (§14), **le
dictionnaire des données** (§15), **les enchaînements** (§16), **le guide
d'exploitation** (§17), **la conformité** (§18), **le parcours guidé**
(§19), **la complétude de la documentation** (§20), **la diffusion**
(§21), **les scénarios d'utilisation par des personas** (§22 — D1127 ;
le plan de test de l'exemple de référence est écarté), **la
maintenance, les contrôles et la supervision** (§23 — D1128), **les
modes opératoires imprimables** (§24 — D1129), **l'assistance — les
questions, les réponses, les commentaires** (§25 — D1132, une
fonctionnalité du socle). L'auteur garde la possibilité d'ajouter
d'autres pièces.

Ses lecteurs ne sont pas que des humains : les descriptions sont
**« exploitables par des IA »** (D124) — le module de chat lit les
données et les descriptions sous les droits de l'utilisateur (D957), le
cas 7 devait faire générer la configuration par l'IA (D1023 —
abandonné, D1518).

## 2. Le carburant — ce que la configuration apporte *(le rang 0, étape 2 — acquis, D1155–D1157)*

**Le principe** (acquis). Tout élément de configuration porte sa
description, en ligne ou par fichier (D810/D767). **Ce que la
documentation doit porter s'écrit en propriété, jamais en
commentaire** (D1100) : le commentaire YAML est pour le lecteur du
fichier, la propriété pour la documentation. Les trois sources de
D1122 — la configuration, ses fichiers complémentaires, les données —
se détaillent ici.

### a. La configuration — ce que chaque élément apporte

| L'élément | Ce qu'il apporte | Décisions |
|---|---|---|
| le projet (`syncytium.yml`) | `name:`, `description:` ; la version du format `from:` ; `visibility:` — ce qui se lit sans droit ; le concepteur nommé (`author:`, `contact:` — en proposition) ; le dossier `resources/` (logos, icônes) | D322, D346, D1083, D1151, D1153 |
| l'environnement | sa `description:` (la nature : la vie courante, le développement), son `storage:`, ses connecteurs ; le journal, le nettoyage, les opérations périodiques — la matière du guide d'exploitation | D1090, D1094, D1091, D1073, D1134 |
| la version | son statut (son dossier — la beta éditée en brouillon), les `release_notes:` — **l'évolution fonctionnelle, écrite par le concepteur** ; les `languages:` ; les écarts calculés par Syncytium | D340, D1101, D1112, D1145 |
| le module | `name:` l'invariant ; `title:` le nom d'usage par langue, `hint:`, `description:` ; son menu, ses tableaux de bord | D416, D439, D1120 |
| l'entité | `name:` l'invariant ; `title:` le nom d'usage par langue ; `label:` (le gabarit du visage), `hint:`, `description:`, l'identité, les états et leur graphe, les validations (`description:`/`message:`), l'historisation, le `rgpd:` ; **et, à l'instance, le nombre de lignes** — dans la limite de ce que le lecteur voit (D1155) | D843, D1116, D1120, D1155 |
| le champ | le type et ses facettes, `label:`, `hint:` (la courte), `description:` (la longue, en Markdown — D1102), `placeholder:`, `required:`, `default:`, les validations, la confidentialité, les `allow:`, le `rgpd:`, `unmapped:`, `from:` (le renommage), `deprecation:` (le remplacement ou l'abandon, obligatoire — D1871) ; **et, à l'instance, ce que le stockage en dit** — le compteur de chaque valeur d'un énuméré, la diversité d'un texte, à l'instant de la consultation (D1155) | D124, D258, D650, D840, D941, D1111, D1155 |
| les opérations | leur `description:`, leur contrat et son degré, leurs effets | D148–D152, D699 |
| les surfaces (`gui:`) | la `description:` de la surface → le masque d'explication ; **le wizard** → un scénario, ses steps en étapes, sa planche | D209, D438, D1130 |
| les groupes | la `description:` affichée, le degré (`reader` compris) — les personas s'y adossent | D414, D1099, D1140, D1127 |
| les types personnalisés et les réglages (`settings.yml`) | leur `description:`, leurs facettes | D359, D991 |
| les connecteurs | `description:` + `describe()` — ce que la classe dit d'elle-même ; les paramètres sans les valeurs confidentielles | D630, D944 |
| les hooks | `describe()` + le fichier md du fonctionnement ; **le hook d'interface est listé** pour que l'administrateur sache quel code tourne chez ses utilisateurs | D645, D778, D918 |
| la reprise | la `description:` des sources et de leurs colonnes (D1100–D1102), celle des règles et de leurs affectations (D1105), les destinataires des rapports | D1100–D1106, D1061 |
| `documentation.yml` | les gabarits des éditions (`templates:` — le cartouche, le filigrane), les pages ajoutées, les sections retenues, les canaux | D1090, D1143, D1145 |
| le moteur | ses dépendances et leurs versions ; la documentation du socle — ce qui est commun à toute application | D924, D645 |

**Les données dans la documentation des entités et des champs**
(D1155) : « la documentation est à enrichir avec les données présentes
dans le stockage. Par exemple, sur un champ ayant un type énuméré,
afficher le compteur d'enregistrements correspondant à une des valeurs
à l'instant de la consultation de la donnée. Sur une entité, le nombre
de lignes disponibles (consultable dans la limite de la vision de
l'utilisateur) ; le but est de compléter les descriptions avec des
éléments de contexte afin de montrer que la documentation est vivante.
L'utilisateur peut ainsi se rendre compte du manque d'utilisation d'une
valeur ou d'une diversité de valeurs faible pour un champ texte,
laissant la place à une étude pour mieux structurer l'information. »
*Mes lectures* : calculé **à la consultation**, jamais stocké (D38 — la
télémétrie par champ, à la volée) ; **dans la limite de ce que le
lecteur voit** — la confidentialité (D25) et la sécurité au niveau
ligne (D70–D76) ; par type — l'énuméré : le compteur par valeur ; le
booléen : vrai, faux, vide ; le texte : les valeurs distinctes, la
diversité (D46/D48) ; le nombre et la date : les bornes observées, les
vides ; la référence : les cibles liées ; l'entité : le nombre de
lignes, la dernière modification ; la forme de chaque type dans
[05-types.md](syncytium/02-modele/05-types.md) (le rang 2) ; au dépôt, le cadre vide (c). **Et
les usages, de la même manière** (D1168) : la documentation d'un
module, d'un écran, d'un rapport, d'une opération dit, à la
consultation, combien de fois il a servi — l'écran ouvert, le rapport
produit, l'opération déclenchée, le wizard mené à son terme — et depuis
quand ; les non utilisés se voient là où ils sont décrits.

### b. Les fichiers complémentaires

La configuration **référence** ce qu'elle ne porte pas en ligne
(D1122) — toujours par `~{…}` (D956/D767), jamais un fichier libre :
un fichier qu'aucune clé ne cite est un orphelin (D1082). Les formes :
**une description par fichier** (`description: ~{README.md}` — le cas
4) ; **une image** — le logo, les icônes, une illustration
(`resources/`, D346) ; **le md d'un hook** (D778) ; **les pages
ajoutées** de `documentation.yml` (§12) — la présentation de
l'entreprise, le guide de démarrage, les textes de la promotionnelle,
les engagements du support, les étapes hors de l'application d'une
planche (§24), la finalité et la base légale d'un traitement (§18) :
tout ce qui s'écrit parce que la donnée ne le dit pas. **Ces textes
sont en Markdown, par langue, toujours versionnés avec la
configuration** (D1156) — un texte complémentaire appartient à une
version — **sauf la page d'accueil, qui est présente sur l'application
de façon globale** : elle vit au projet, hors des versions (*ma
lecture* : la page de `visibility:` et l'accueil de l'application —
`home:` dans `syncytium.yml`, en proposition).

### c. Les données de l'instance

Ce que l'application a vécu entre dans sa documentation (D334) :
**les usages** — les compteurs, la diversité, les plus fréquents, les
moins utilisés, les non utilisés (§8, §23) ; **les questions et les
réponses** de l'assistance (§25, D1132) — la F.A.Q. de chaque écran ;
**la reprise** — ses passages, ses compteurs, ses anomalies
(migration.md) ; **les versions servies** et leur appel (D742). Cette
source n'existe qu'à l'instance : **la documentation du dépôt montre
ces chapitres vides, avec leur cadre** (D1157 — le frottement 9 du tiny
soldé).

### d. Les langues

Une seule langue au modèle → les textes en texte simple ; plusieurs →
la langue précisée, sinon une erreur d'ingestion (D1101). La
documentation suit : celui qui lit dedans lit dans la langue de son
profil ; une édition se construit dans la langue de l'émetteur, jamais
dans une langue que la version ne connaît pas (D1144) — acquis (D1157).

**Les textes du moteur** (D1160) : les libellés, les intitulés, les
gabarits que la documentation ajoute d'elle-même (« Les champs »,
« Obligatoire », le cartouche…) **sont génériques** ; **les langues
portées par Syncytium se trouvent dans un fichier de configuration**
du moteur ; **ajouter une langue revient à définir tous les items pour
cette langue** ; **chaque item est codifié et unique**. *Mes lectures*
: un catalogue par langue, une clé par item (`documentation.fields`,
`documentation.required`…) ; un catalogue incomplet ou une clé en
double est une erreur au démarrage ; les langues d'une version
(D1101) sont prises parmi celles du moteur — une langue que le moteur
n'a pas s'ajoute d'abord à lui ; l'emplacement du fichier relève du
domaine 7. **La facette documentation d'un composant repose sur ces
codes et ce fonctionnement** (D1161, §13).

## 3. Les lecteurs *(le rang 0, étape 1 — acquis : le principe D1139–D1147, les rôles D1148–D1153, la table D1154)*

### Le principe

*(Sept énoncés, arbitrés un à un le 08/10/2026 — D1139 à D1147 ; le
principe des lecteurs est acquis. Les rôles suivent.)*

1. **Une projection, pas un document** (D1139 — acquis). La
   documentation est la projection de la configuration pour un lecteur
   et des droits (D334 — le partage sous les règles d'accès ; D44 —
   « Syncytium se décrit lui-même »). Il n'y a pas une documentation
   par lecteur : il y a une matière, et autant de vues que de lecteurs.
2. **Les lecteurs sont des rôles** (D1140 — acquis, enrichi). Une
   personne en tient plusieurs ; dans une TPE, le dirigeant est souvent
   le décideur, le responsable de traitement et le prospect de la
   version suivante. La documentation s'adresse au rôle ; la personne
   choisit la vue. Les rôles qui ont un compte sont **les degrés**
   (D699) — **`reader`**, `user`, `manager`, `administrator` — et le
   compte technique (D28) ; **le concepteur n'en est pas un** (D1153) :
   un rôle sans compte ni degré, détaché des utilisateurs et des
   administrateurs, qui lit au dépôt ; **le degré `reader` est nouveau**
   (D1140) :
   « les documentations mises à disposition sans possibilité d'accéder
   au détail » — le décideur, le DPO, l'auditeur, l'hébergeur lisent
   ainsi dedans, sans toucher une donnée. Les autres rôles — l'usager,
   le prospect — ne sont connus de Syncytium que comme destinataires
   d'une édition.
3. **On ne lit que ce que l'on voit** (D1141 — acquis). Le lecteur qui a un compte et un
   groupe (D28, D699) lit la documentation telle que l'application la
   lui sert : filtrée par sa confidentialité (D25), ses `allow:`
   (D886), les versions publiées (D99) ; ce qu'il ne voit pas à l'écran
   n'existe pas davantage dans sa documentation — une entité invisible
   n'y a ni page, ni entrée, ni trace (l'esprit de D193).
4. **Le lecteur sans compte lit une édition** (D1142 — acquis). Qui
   doit lire sans manipuler reçoit un compte au degré `reader` (D1140)
   ; qui n'entre pas du tout dans l'application — l'usager, le
   prospect, l'auditeur de passage, l'hébergeur — reçoit une
   **édition** : un extrait figé, sorti de l'application sous une forme
   qui se transporte (§11, §21). **Seuls les degrés `manager` et
   `administrator` préparent une édition**, restreinte à leurs droits
   — et en deçà s'ils le veulent —, **et décident de la diffuser à des
   personnes externes à l'application**. **L'édition porte un
   cartouche** — en en-tête ou en pied de page — **qui référence le
   numéro de version, la date et l'auteur de l'édition** ; la page de
   garde, l'en-tête, le pied et le format se décrivent avec le langage
   des rapports, le `template` (D1143, §12). Pour une
   édition publique, rien de confidentiel et aucune donnée (*ma
   lecture*) ; préparer et diffuser sont des actes journalisés, comme
   l'export (D43/D196 — *ma lecture*).
5. **Dans sa langue, à sa version** (D1144, D1145 — acquis). Celui qui
   lit dedans lit dans la langue de son profil — choisie parmi les
   langues permises du modèle (D217/D1101), donc toujours connue ; si
   une version retire la langue de son profil, la langue par défaut de
   la version le sert, la première de la liste (D1101 — *ma lecture*,
   le seul cas « hors de la liste ») — et à la version qui lui est
   servie (D1123–D1124). **L'édition se construit dans la langue de
   l'émetteur et dans la version que l'émetteur exploite** ; elle **ne
   peut pas se construire dans une langue que la version ne connaît
   pas** ; une édition d'une version **beta** est possible — il faut
   pouvoir vérifier qu'une beta fournit la documentation attendue —
   **et le document est alors marqué « brouillon »** : un filigrane de
   fond de page, dont le texte vaut « Beta vx.y.z.w » par défaut, se
   personnalise ou s'omet (D1145 — un item du gabarit, §12) ;
   l'émetteur peut faire appel à une version antérieure, sans intérêt.
6. **Une matière, plusieurs formes, plusieurs niveaux de lecture** (D1146 — acquis). Le
   même lecteur retrouve la même matière sous la forme qui convient au
   moment — le masque à l'écran (§7), la page de documentation, la
   planche imprimée (§24), l'édition machine (le contexte,
   l'information — la BI, l'IA) — et à la profondeur qui lui convient :
   la vue d'ensemble, le module, le détail (D1138) ; aucune forme ne
   dit autre chose que les autres, chaque niveau résume exactement le
   suivant.
7. **L'assistant est un lecteur comme un autre** (D1147 — acquis). Le module de chat
   (D957) lit la documentation aux droits de l'utilisateur qui
   l'interroge (D958) — ni plus, ni moins ; l'analyste de BI de même,
   aux droits de son compte.

### Les rôles

*(Les douze rôles et leurs noms sont acquis — D1148, D1152, D1153 ; le
glossaire les porte sous « Lecteur ».)*

| Le rôle | Qui c'est | Ce qu'il cherche | Lit dedans ou une édition |
|---|---|---|---|
| **le concepteur** | celui qui écrit la configuration (le glossaire) — **un rôle sans compte ni degré** (D1153) : il peut laisser le projet aux administrateurs sans accéder à l'application ni à ses données | le modèle complet, les règles, les écarts, les hooks, la reprise, la complétude | **par les fichiers de `syncytium document`** (le canal 2, un produit — D1348) **ou dans son propre environnement**, la sandbox (D907) — D1353 ; dedans seulement s'il reçoit un compte, à son degré comme un autre ; la documentation le nomme — celui qui a conçu l'application, le contact des demandes d'évolution |
| **l'administrateur** | celui qui fait tourner l'instance — le degré `administrator` (D699) | les environnements, les connecteurs, le journal, les opérations, le registre, les groupes | dedans |
| **le responsable métier** | le degré `manager` (D699) — celui qui répond aux questions (§25) et pilote un module | les parcours de son module, les personas, les règles qui s'y appliquent, les usages | dedans |
| **l'utilisateur** | l'opérateur, le degré `user` | ce que fait chaque écran, chaque champ, chaque opération ; la procédure sur une page, posée sur le bureau (D1129) | dedans — les masques, les pages, les planches imprimées |
| **le décideur** | le dirigeant | ce que l'application couvre et comment les choses se tiennent — en une image ; ce qui change ; ce que les usages disent | dedans, au degré `reader` (D1140) — ou à son degré s'il opère |
| **l'analyste** (BI) | un compte technique ou nominatif qui lit les données | le dictionnaire, le modèle physique, l'édition machine, les clés, l'historique | dedans, sous ses droits |
| **l'assistant IA** | le module de chat (D957) | le mode d'emploi filtré par les droits de l'utilisateur qui l'interroge (D958) | dedans, aux droits de l'utilisateur |
| **le technicien** | le consommateur des API (D334), un compte technique (D28) | le contrat de chaque version publiée, les champs exposés, les exemples | dedans, les versions publiées (D99) ; ou l'édition HTML publiée (§21) |
| **l'usager** | la personne dont les données sont traitées | ce que l'application sait d'elle, pourquoi, combien de temps, ses droits | une édition, sur sa demande : **l'extraction des traitements et des informations qui la concernent**, exécutée par un responsable métier ou un administrateur (D1149) |
| **le DPO** (l'auditeur aussi — D1152) | le responsable de traitement, celui qui contrôle | le registre complet, les droits, les accès journalisés, les transferts | dedans, au degré `reader` ; une édition pour l'auditeur de passage |
| **l'hébergeur** | l'exploitant de l'infrastructure, souvent un prestataire | le D.A.T., le guide d'exploitation — sans les secrets (D944) | dedans, au degré `reader`, ou une édition |
| **le prospect** (le partenaire aussi — D1152) | celui à qui l'on montre l'application | ce qu'elle fait, à quoi elle ressemble, ce que vaut le socle | **le mode public** (D1150) : une page de présentation, construite par défaut et mise à disposition sans aucun droit ; `visibility:` (D1151) — le concepteur peut rendre le projet privé |

**Les neuf documentations et leurs lecteurs** (D1154 — acquis) :

| La documentation | Les lecteurs | Le filtre |
|---|---|---|
| 1. Fonctionnelle | l'utilisateur, le responsable métier, le décideur | les droits du groupe : on ne lit que ce qu'on voit ; la langue du profil |
| 2. Information (BI, IA) | le concepteur, l'analyste, l'assistant, le décideur (la vue d'ensemble) | le concepteur lit tout, au dépôt ; l'analyste et l'assistant sous les droits de leur compte |
| 3. Développeur | le concepteur, le technicien | les versions publiées (D99) ; les hooks et la configuration au concepteur seul, au dépôt |
| 4. D.A.T. | l'administrateur, le concepteur, l'hébergeur | jamais une valeur confidentielle (D944) |
| 5. Réglementation | l'usager, le DPO, l'administrateur | l'usager : une édition sur sa demande, l'extraction de ce qui le concerne (D1149) ; le DPO : tout le registre |
| 6. Promotionnelle | le prospect, le dirigeant | le mode public (D1150, `visibility:` — D1151) : se diffuse sans aucun droit — rien de confidentiel, aucune donnée |
| 7. Maintenance, risques, améliorations | l'administrateur, le responsable métier, le décideur ; le concepteur s'il a accès | à l'instance ; le journal à l'administrateur (D737 le donnait au concepteur ; détaché de l'instance par D1153, il ne le lit plus) |
| 8. Projet et support | le dirigeant, l'administrateur, l'utilisateur (signaler, demander) | ouverte à l'entreprise |
| 9. Guide d'exploitation | l'administrateur, l'hébergeur | sans les secrets |
| **le modèle de données** (§5) — transversal | tous, chacun à son niveau | la vue d'ensemble dans la fonctionnelle et la promotionnelle ; la vue du module dans la fonctionnelle et l'information ; la vue de l'entité, le modèle physique et le dictionnaire dans l'information |

**Le modèle de données** a sa maison dans l'information (2) — entier,
à ses trois niveaux, avec le modèle physique et le dictionnaire — ; la
fonctionnelle (1) en porte la vue d'ensemble et la vue du module, aux
libellés, sans les types ; la promotionnelle (6) la vue d'ensemble
seule, comme l'image de ce que l'application couvre. Il irrigue les
autres sans y figurer en diagramme : la réglementation lit le registre
entité par entité, le développeur le contrat d'API entité par entité ;
le D.A.T. montre les connexions, pas le modèle.

## 4. Le dictionnaire de la donnée — la documentation de l'information (D1241, D1243) *(le rang 2, étape 1 — acquis, D1241–D1265 : le périmètre, le titre, l'ordre, les cinq parties et les annexes)*

**« Cette documentation est centrée sur la donnée et la configuration du
projet. »** (D1241) — ce que l'application sait, à une version donnée,
et ce que le concepteur a écrit pour le dire ; un chapitre y entre s'il
décrit la donnée ou la configuration de la version, sinon il appartient
à une autre documentation (le développeur, l'exploitation,
l'architecture). Les noms sont ceux de la configuration (la langue du
modèle — D335), les types ceux du catalogue.

**Le titre et les quatre axes** (D1243) : **« Ce document s'intitulera
"Le dictionnaire de la donnée" : sa structure, ses évolutions, son
origine et son usage. »** Le dictionnaire des données de §15 n'est plus
une annexe : il est le document entier. **Les hooks n'y apparaissent
pas comme notion** (D1244) : « Les hooks s'intégreront au document sans
que la notion de hook apparaisse » — le lecteur voit une opération, un
type, un stockage ; la facette (D1158) livre la description, l'assembleur
ne dit pas d'où elle vient ; l'inventaire des hooks et comment en écrire
un vont à la documentation du développeur. **La configuration entière
et dépliée en annexe** (D1245) : « La configuration dans son intégralité
et dépliée (à l'exception des clés confidentielles) sera portée en
annexe de ce document. La configuration en json ou yaml sera
exploitable pour l'IA. » — l'édition machine de §11, un seul objet, deux
rendus ; **dépliée** (D1250) = un seul arbre : les `~{…}` résolus, les
fichiers complémentaires inclus, les défauts du socle écrits aux trois
niveaux comme si le concepteur les avait posés (D1239), les textes du
catalogue dans les langues de la version.

**L'intégralité et la confidentialité** (D1247) : **« Le dictionnaire de
données décrit l'intégralité des données et affiche le niveau de
confidentialité de l'information. Seules les clés confidentielles
(marquées par "*") n'apparaissent pas dans la documentation. »** Le
dictionnaire n'est pas filtré par les droits de son lecteur : tout champ
y est, avec son niveau (`confidentiality:`) ; ce qui disparaît, ce sont
les valeurs des clés `*` de la configuration — les secrets des
environnements (D944). L'annexe A suit la même règle. **Le chapitre des
données** (D1248–D1249) : « les informations extraites sont celles de
la visibilité de la documentation », **« à interpréter par "les données
stockées dans la base de données couverte par le meta-modèle sont
celles que l'utilisateur a le droit de consulter" »**. Deux régimes
dans le même document : le modèle, intégral pour tous (D1247) ; les
données de l'instance, aux droits du lecteur — un champ qu'il ne peut
lire reste décrit, ses volumes, sa diversité, ses valeurs ne lui sont
pas servis.

**L'exhaustivité** (D1246) : **« La documentation fonctionnelle décrit
ce qui est accessible à un utilisateur. Le dictionnaire de données
décrit l'exhaustivité de la donnée. Le dictionnaire de données comble
les informations manquantes de la documentation fonctionnelle. »** La
fonctionnelle est un extrait du dictionnaire : ce qui a une entrée de
menu, un écran, un libellé (D1195) ; le dictionnaire dit tout le reste —
les entités sans entrée, les internes, les champs que les écrans ne
montrent pas, les formules, les messages, les droits — aux droits du
lecteur. *Ma lecture, en proposition* : le dictionnaire marque ce que la
fonctionnelle ne montre pas, pour que le décideur sache ce qui vit hors
de l'écran.

**Le plan — acquis** (D1241–D1265) : cinq parties dans l'ordre de
l'auteur (D1261) — la couverture, la structure avec ses évolutions, le
stockage, l'origine, l'usage — puis les annexes ; les quatre axes de
D1243 sont les quatre lectures de chaque élément (les évolutions à
l'entité et au champ — D1257) ; la forme est celle de la fonctionnelle (D1189) ; les chapitres de
l'exploitation et de l'API ont rejoint §17 et §10 (D1242).

| Partie | Chapitre | Contenu | Source |
|---|---|---|---|
| **1. La couverture** | | le cartouche, le filigrane Beta (D1142, D1145) | commun |
| **2. La structure, avec ses évolutions** *(acquise, D1251–D1258)* | **2.1 La version** | le projet (le nom, la description, la version du format), le numéro, le statut (D338/D340), les langues, les notes de version — ni les environnements ni les storages, qui sont au guide d'exploitation (D1251) | `syncytium.yml`, `version.yml` |
| | **2.2 Le modèle** | les trois vues de §5 — l'ensemble, le module, l'entité — par les noms (D1218) ; puis une section par module, une sous-section par entité : la description, les identités nommées (D1170–D1171), le visage (`label:`), l'historisation — et comment lire les instantanés (D168–D173) —, le `rgpd:` ; **la table des champs, par groupe** (D1273 — une section par groupe, l'implicite en tête ; l'identité `identity:` nommée « identity » par défaut, D1304) — le nom, le type en clair et ses facettes *tel qu'appliqué*, les réglages fondus (D1253), le libellé en complément dans la langue du document, l'aide, l'obligation, le défaut, le niveau de confidentialité (D1247), **les exceptions d'écriture** (D1311 — vide quand le champ suit son entité, les groupes quand son `allow:` s'en écarte) ; une liste de valeurs composées en sous-table, nommée `entité.champ` (D1271, D1274) ; **les règles de l'entité** (D1254) — les validations (la règle, sa description, son message en gabarit), les calculés et leurs formules, les états avec leur graphe et leurs transitions, les automatismes ; **les évolutions de l'entité et de chaque champ** (D1257–D1258, §9) — « depuis la version x » dans la table ; **une section par champ** (D1283) après la table : la description détaillée, l'historique (ajouté, renommé — `from:` —, retypé, déprécié avec son remplacement, supprimé, avec la version et son statut) **et les évolutions à venir** (D1285 — ce que la beta changera), les opérations qui l'écrivent et les règles qui le lisent, la télémétrie (D1216) ; toutes les entités, tous les champs (D1246–D1247) | calculé, les entités, la facette des types |
| **3. Le stockage** *(acquis, D1255, D1260–D1261, D1292–D1300)* | | **les données telles qu'elles sont stockées** (D1260) — « le connecteur storage matérialise le stockage des types dans la base de données » ; pour tout outil de BI qui se connecte aux données sans passer par Syncytium, par le nom stable de l'instance quand le connecteur le publie (D2139) : par entité sa table, par champ sa colonne, son type physique et sa conversion, les clés, **les index dérivés des critères de recherche et de sélection du modèle, chacun avec son origine** (D1292), **les partitions** (D1293, D1300 — `partition:` à l'entité), les tables de liaison et de l'historique, les tables de Syncytium signalées ; la correspondance du nom logique au stockage (D630, D1255) — le `describe(model)` rend ce que les règles de transcription produisent pour le modèle en paramètre, une fonction pure de la configuration (D645, D1299), `get_instance()` lisant la base en place ; *ma lecture, à confirmer* : par famille de storage présente dans la configuration, sans nommer les environnements ; servi par une instance, celui de son storage | la facette stockage des types (D683), le storage |
| **4. L'origine** *(acquise, D1262, D1302)* | **4.1 Reprise des données** | le nom de la configuration (D1256, D1259) ; **six sections** (D1302) — le déclaré : la migration déclarée, les sources (les colonnes lues et écartées), les règles (les champs mappés, les destinataires), le graphe source → cible dans les deux sens (l'index 5.1 lu depuis l'autre bout) ; l'observé, à l'instance : le modèle lu et ses versions, les passages (la couverture, les clés d'origine par statut, le refusé et ses motifs) ; le guide d'exploitation dit comment lancer et lire les rapports ; une section par migration ([le module `_migration`](syncytium/10-administration/09-migration.md)) | la reprise |
| | **4.2 Les imports** | ce qui entre par fichier : pour chaque entité importable, le gabarit de §14 (D1211) par les noms — les colonnes, la clé de rapprochement ; le fichier se télécharge depuis l'écran d'import ; quand les modules sont fermés et que la reprise seule écrit, le chapitre le dit et renvoie à la description de la reprise (D1312) | calculé |
| | **4.3 Les opérations** | ce qui crée ou modifie une donnée hors saisie : les opérations par entité cible, leur contrat (ce qu'elles lisent, ce qu'elles écrivent), leurs effets, les valeurs par défaut posées à la création ; chaque champ écrit par une opération le dit dans sa ligne de la partie 2 | les entités, les md des opérations |
| **5. L'usage** *(acquise, D1263–D1265)* | **5.1 Où sert chaque champ** | l'index par entité et par champ, sur le graphe de D1198 : les formules, les validations, les opérations, les règles de reprise, les rapports, les écrans qui lisent un champ ; qui référence une entité ; l'analyse d'impact ; la vue transversale des règles, par le graphe (D1254). **Sa lisibilité, par le pli** (D1263, D1313 — mesuré sur l'article de l'entrepôt : une, onze, quarante-sept lignes) : la synthèse en une ligne par entité ; le détail replié aux champs qui pèsent — lus par une formule, une validation, une règle de reprise ou un rapport —, les usages triviaux omis ; l'exhaustif sur demande — la zone du champ (D1216) dans la documentation servie, l'annexe dans l'édition | calculé |
| | **5.2 Les droits** | **la matrice des droits** (D1264 : « la visibilité est simple et rapide ») — les entités en lignes, les groupes en colonnes, les quatre actes et les opérations permises dans la case, la condition d'état quand il y en a une (D1172) ; la composition des groupes (D1099), le degré (D699) ; les profils de confidentialité lus comme « qui voit » chaque niveau | `groups.yml`, `settings.yml` |
| | **5.3 Les données** | **une façon d'exploiter la télémétrie de Syncytium** (D1265) — §8 : les volumes par entité, la synthèse ; le détail par champ dans la zone sur demande (D1216) ; à l'instance seulement, sur les données que le lecteur a le droit de consulter (D1248–D1249) ; la liste des indicateurs par type, à l'étape 5 du rang 2 | l'instance, la télémétrie |
| **Annexes** *(acquises, D1261)* | **A. La configuration dépliée** | entière, les clés `*` retirées (D1247), le niveau de confidentialité affiché ; lisible dans le document, JSON ou YAML pour la machine et l'IA (D1245) ; l'arbre des réglages y reste lisible (D1253) | calculé |
| | **B. Le glossaire des types** | les types du catalogue et les types personnalisés employés par la version, en clair : la forme, les contraintes, l'exemple — construit des livraisons du hook de type (D1180, D1301) | calculé |

## 5. Le modèle de données — la représentation graphique (D1119)

**« Il faut ajouter un volet "modèle de données" de type UML pour
faciliter la lecture » ; « le modèle de données, au-delà d'une
description littérale, est à représenter graphiquement pour que le
modèle soit facilement perceptible par un opérateur ou un
décideur. »** (l'auteur, le 04/10/2026). Le modèle se lit donc deux
fois : en tables (§4) et en diagrammes — et le diagramme s'adresse
aussi à ceux qui ne liront jamais la table.

**Acquis** : un volet « modèle de données », graphique, de type UML,
**calculé depuis la configuration** — rien à dessiner, le modèle est
déjà là (le patron des écarts, D1112) ; pour le concepteur,
l'opérateur et le décideur.

**Les trois vues — amendées par D1213–D1214** (l'auteur : « on pose
une vue générale par module, une vue générale de l'ensemble des
entités de l'application, puis pour chaque module, une vue sélective
inspirée du global mais limitée aux items du module et à ses
interactions ») :

| La vue | Ce qu'elle montre | Pour qui | Où |
|---|---|---|---|
| **les modules et leurs liens** | une boîte par module ; **la flèche dans le sens de la dépendance** — de qui référence vers qui est référencé —, un seul trait par sens, sans poids ; **les associations dérivées font flèche aussi** : la vue montre les liens bidirectionnels (D1266) | le décideur ; l'opérateur qui découvre | en tête de la fonctionnelle (§6, chapitre 1) et du dictionnaire (§4, partie 2) |
| **l'ensemble des entités** | toutes les entités de la version, par module, en diagramme de classes — **le nom du module, de l'entité et du champ seulement**, aux styles ci-dessous ; les listes en liens | le décideur ; le concepteur | le dictionnaire (§15), la documentation de l'information |
| **le module, en vue sélective** | **module par module** (D1269) : toutes ses entités avec **tous leurs champs**, les calculés compris, aux styles ci-dessous ; les compositions et les associations portées par les liens, non par une ligne ; les liens vers les entités des autres modules posés, ces entités **sans leurs champs**, dans leur paquetage | l'opérateur du module ; le concepteur | le chapitre du module (§6, chapitre 3) ; la partie 2 du dictionnaire (§4) |

*(Ma « vue de l'entité » de D1119 tombe : la table du dictionnaire la
remplace.)*

**Les styles du diagramme** (D1213 — remplacent ma correspondance UML
de D1119 : la visibilité `+#-`, le `/nom`, le `{id}` tombent) :
**souligné** pour les identifiants ; *italique* pour les champs
calculés ; « * » pour les champs sécurisés (une confidentialité
au-dessus de `public`, D25) ou `rgpd:` (D695) ; **gras** pour les champs
servant de référence dans d'autres entités ; les listes — les
associations, les compositions — **en liens** ; **aucun type au
diagramme**, la table le dit. Ce qui demeure de D1119 : le module → le
paquetage ; `inheritance:` → la généralisation ; `states:` → **un
diagramme d'états** à part, les valeurs du statut et les passages
permis (D422) — le véhicule (cas 3) en a un. La table détaillée dans
[entity.md](syncytium/02-modele/02-entite.md).

**Les groupes de champs** (D1273, D1279 — dans `fields:`, une clé à
`title:` et `fields:` sans `type:`, entity.md) :
le diagramme fait **un compartiment titré par groupe** dans la classe,
l'implicite en tête ; une classe de quarante champs se lit alors par
blocs. Mermaid ne dessine pas de compartiment titré (la même réserve
que les marques, l'outil au domaine 7) ; PlantUML le fait (`-- Les prix
--`). **Une structure interne se nomme par son entité** : `article.tarifs`
(D1274).

**Les diagrammes s'appuient sur les noms, invariants** (D1218) — un
seul jeu de diagrammes, quelle que soit la langue et quelle que soit la
documentation ; **les libellés décrivent** le module, l'entité ou le
champ et « viennent apporter un complément dans la langue du lecteur »
— dans la table du dictionnaire et dans les sections, jamais à la place
du nom sur le diagramme. *(Ma lecture « l'édition fonctionnelle montre
les diagrammes avec les libellés » est écartée.)*

**La forme dépend de l'architecture technique et des modes de rendu**
(D1126) : ce document dit ce que le diagramme montre, pas comment il
se dessine. Les exemples ci-dessous sont écrits en Mermaid
(`classDiagram`, `flowchart`, `stateDiagram-v2`) parce qu'un texte de
diagramme se lit dans le dépôt et se rend sur GitHub ; l'outil —
Mermaid, PlantUML, un SVG calculé — se choisit au domaine 7.

**Le rendu vérifié** (le 13/10/2026, Mermaid 10.9.1, dans un navigateur —
l'étape 2 du rang 2) : les quatre exemples ci-dessous se rendent. Deux
contraintes de Mermaid, à retenir pour le domaine 7 : **un `namespace`
ne peut pas porter le nom d'une classe** (« Setting tiers as parent of
tiers would create a cycle » — le module `tiers` et l'entité `tiers` du
cas 5) : le rendu préfixe le paquetage (`module_tiers`) ou choisit un
outil qui l'accepte ; **les styles de D1213 — souligné, italique, gras,
« * » — ne se rendent pas dans les membres d'une classe Mermaid**, qui
n'accepte ni balise ni creole (le texte s'affiche tel quel) : PlantUML
(le creole `__nom__`, `//nom//`, `**nom**` dans les membres) ou un SVG
calculé les portent ; les exemples Mermaid écrivent donc les noms sans
leurs marques.

**Le nom d'usage — `title:` (D1120).** `name:` est l'invariant du
module et de l'entité, quelle que soit la langue (D124/D335) ; `label:`
le gabarit d'*un enregistrement* (« `{code} — {libelle}` »). **`title:`
et `description:`, déclinés par langue, complètent `name:`** : le
`title:` est le texte que montrent l'entrée de menu par défaut (D186),
la vue d'ensemble fonctionnelle et les titres de la documentation —
« Produit fabriqué », « Ligne de nomenclature » ; texte simple à une
langue, par langue à plusieurs (D1101) ; sans lui, le `name:`. *Mes
lectures* : au singulier, le pluriel n'est pas une propriété ; le même
`title:` que celui des surfaces — **confirmées** (D1277) : l'entrée de
menu par défaut l'emploie tel quel, le `label:` de l'entrée (D1237) dit
le pluriel voulu ; un formulaire sans `title:` prend celui de l'entité.

**La vue des modules et de leurs liens du cas 5** (D1214, la première
vue ; D1266) — une boîte par module ; la flèche dans le sens de la
dépendance, un seul trait par sens, sans poids ; les associations
dérivées font flèche aussi. Dans le cas 5, les quatre couples liés le
sont dans les deux sens — la référence dans un sens (`ligne_vente →
article`), l'association dérivée dans l'autre (`article.commandes_vente`)
— : quatre traits à deux têtes, et **deux têtes sont deux dépendances**
(D1267 : « Une association dérivée en face de chaque référence reste une
dépendance. Enlevé le module et l'association ne tient plus ») ;
`commande` et `stock`, `tiers` et `stock` ne se touchent pas. Une seule
tête quand un seul sens existe ; le même trait pour la référence et
l'association dérivée. *(Rendu vérifié.)*

```mermaid
flowchart LR
  technique[technique]
  tiers[tiers]
  commande[commande]
  stock[stock]
  technique <--> tiers
  technique <--> stock
  technique <--> commande
  commande <--> tiers
```

**La vue de l'ensemble des entités du cas 5** (la deuxième vue), telle
que Syncytium la calculerait — dix-huit entités, quatre paquetages, un
trait par couple : **la généralisation** par le triangle, **la
composition** par le losange plein et le trait plein, **la référence**
par la flèche simple, **l'association dérivée par le losange vide et le
pointillé** (D1268 — dix traits sur le cas 5, du côté de l'entité qui la
porte), **les cardinalités** gardées — l'obligation et la multiplicité
que le nom ne dit pas ; le parent sans annotation, puisqu'il
s'instancie (D143, D1558) ; les paquetages préfixés `module_` (la
contrainte Mermaid ci-dessus). *(Rendu vérifié.)*

```mermaid
classDiagram
  direction LR
  namespace module_technique {
    class article
    class fabrique
    class semi_fini
    class fantome
    class nomenclature
  }
  namespace module_tiers {
    class tiers
    class client
    class fournisseur
    class adresse
    class contact
  }
  namespace module_commande {
    class commande_vente
    class ligne_vente
    class commande_achat
    class ligne_achat
  }
  namespace module_stock {
    class depot
    class emplacement
    class niveau
    class mouvement
  }
  article <|-- fabrique
  article <|-- semi_fini
  article <|-- fantome
  tiers <|-- client
  tiers <|-- fournisseur
  fabrique *-- "0..*" nomenclature
  semi_fini *-- "0..*" nomenclature
  fantome *-- "0..*" nomenclature
  nomenclature --> "1" article
  article --> "0..1" fournisseur
  article --> "0..1" depot
  article --> "0..1" emplacement
  fabrique --> "0..1" client
  tiers *-- "0..*" adresse
  tiers *-- "0..*" contact
  commande_vente --> "1" client
  commande_vente *-- "0..*" ligne_vente
  ligne_vente --> "1" article
  commande_achat --> "1" fournisseur
  commande_achat *-- "0..*" ligne_achat
  ligne_achat --> "1" article
  emplacement --> "1" depot
  niveau --> "1" article
  niveau --> "1" depot
  niveau --> "1" emplacement
  mouvement --> "1" article
  mouvement --> "0..1" depot
  mouvement --> "0..1" emplacement
  article o.. "0..*" ligne_vente
  article o.. "0..*" ligne_achat
  article o.. "0..*" mouvement
  fabrique o.. "0..*" client
  client o.. "0..*" commande_vente
  fournisseur o.. "0..*" commande_achat
  fournisseur o.. "0..*" article
  depot o.. "0..*" niveau
  depot o.. "0..*" mouvement
  emplacement o.. "0..*" mouvement
```

**La vue sélective du module `technique` du cas 5** (la troisième vue —
D1214 : « inspirée du global mais limitée aux items du module et à ses
interactions » ; D1269 : « tous les champs (y compris les champs
calculés). Les compositions et associations sont portées par les liens
… les liens vers les autres modules et entités sont positionnés (sans
mettre les champs dans ces entités liées hors du module) ») : les cinq
entités du module avec tous leurs champs de valeur — l'article en a 33
sur 47 — ; **tout champ qui pointe vers une entité est un lien, son nom
en étiquette, un lien par champ** (D1270 : « Pour une référence, un lien
avec une flèche est son nom en étiquette. Pas besoin de le rappeler dans
l'entité ») — la référence en flèche, la composition en losange plein,
l'association dérivée en losange vide et pointillé (D1268) ; **une liste
de valeurs composées est une structure interne** (D1271 : une classe
nommée par son entité — `article.tarifs`, `article.stock_par_emplacement`
(D1274) —, composée par l'article, ses références en liens) ; les entités liées des autres
modules dans leur paquetage, sans champs ; les liens posés sont ceux que
le module déclare (D1272). *(Rendu vérifié ; les marques de D1213 —
souligné, italique, « * », gras — absentes, Mermaid ne les porte pas :
`code` et `complement` seraient soulignés, `nature`, `dormant` ou
`dernier_fournisseur` en italique, `prix_revient` étoilé.)*

```mermaid
classDiagram
  direction LR
  namespace module_technique {
    class article {
      code
      complement
      libelle
      libelle_secondaire
      type
      famille
      sous_famille
      perissable
      gestion
      matieres
      unite_stock
      unite_commande
      unite
      poids
      longueur
      largeur
      epaisseur
      volume
      ean13
      stock_minimum
      stock_maximum
      quantite_economique
      prix_revient
      prix_moyen_pondere
      prix_achat
      actif
      date_creation
      date_modification
      plans
      gere_en_stock
      dormant
      derniere_sortie
    }
    class tarifs["article.tarifs"] {
      tranche
      date_application
    }
    class stock_par_emplacement["article.stock_par_emplacement"]
    class fabrique {
      nombre_composants
      nombre_operations
      temps_gamme
    }
    class semi_fini {
      nombre_composants
      nombre_operations
      temps_gamme
    }
    class fantome {
      nombre_composants
      nombre_operations
      temps_gamme
    }
    class nomenclature {
      numero
      nature
      designation
      quantite
      unite
      rendement
      operation
      jalon
      temps_preparation
      temps_ouverture
      temps_attente
      nombre_ouvriers
      validite
      quantite_nette
    }
  }
  namespace module_tiers {
    class tiers
    class fournisseur
    class client
  }
  namespace module_stock {
    class depot
    class emplacement
    class mouvement
  }
  namespace module_commande {
    class ligne_vente
    class ligne_achat
  }
  article <|-- fabrique
  article <|-- semi_fini
  article <|-- fantome
  article *-- "0..*" tarifs : tarifs
  article *-- "0..*" stock_par_emplacement : stock_par_emplacement
  tarifs --> "1" tiers : tiers
  stock_par_emplacement --> "1" emplacement : emplacement
  fabrique *-- "0..*" nomenclature : nomenclature
  semi_fini *-- "0..*" nomenclature : nomenclature
  fantome *-- "0..*" nomenclature : nomenclature
  nomenclature --> "1" article : composant
  article --> "0..1" fournisseur : fournisseur_defaut
  article --> "0..1" fournisseur : dernier_fournisseur
  article --> "0..1" depot : depot_expedition
  article --> "0..1" depot : depot_reception
  article --> "0..1" depot : depot_fabrication
  article --> "0..1" depot : depot_consommation
  article --> "0..1" emplacement : emplacement_expedition
  article --> "0..1" emplacement : emplacement_reception
  article --> "0..1" emplacement : emplacement_fabrication
  article --> "0..1" emplacement : emplacement_consommation
  fabrique --> "0..1" client : client_defaut
  fabrique --> "0..1" client : dernier_client
  article o.. "0..*" ligne_vente : commandes_vente
  article o.. "0..*" ligne_achat : commandes_achat
  article o.. "0..*" mouvement : mouvements
  article o.. "0..*" mouvement : mouvements_par_emplacement
  fabrique o.. "0..*" client : clients
```

**Le diagramme d'états du véhicule** (le cas 3 — `states: statut`,
D422 : les valeurs du champ-statut, les passages permis, les droits de
chaque état ; D1276) : **un diagramme par entité qui déclare `states:`**,
dans sa sous-section (la partie 2 du dictionnaire) et dans la section
de son entrée de menu (la fonctionnelle, D1195) ; un dérivé hérite du
cycle de vie de son parent. **Le trait porte la cible et la condition
telle qu'écrite** (`when:`), pas de verbe inventé — le nom de
l'opération qui déclenche le passage s'il y en a une ; la naissance par
le `default:` ; **les actes permis (`allow:`) en note**, la table des
états qui suit porte le détail — les actes, la condition, la description
de chaque état. Dans la fonctionnelle, le libellé de l'état et la
description du passage remplacent l'expression. *(Rendu vérifié.)*

```mermaid
stateDiagram-v2
  direction LR
  [*] --> creation : default
  creation --> actif
  actif --> cloture : date_vente is not null
  cloture --> [*]
  note right of creation : create, read, update, delete
  note right of actif : create, read, update
  note right of cloture : read
```

Le tiny (§13) donne la plus petite vue possible : le paquetage
`annuaire`, la classe `personne`, quatre attributs, deux `{id}`.

## 6. La documentation fonctionnelle *(le rang 1, étape 2 — le plan acquis, D1183–D1189 ; un extrait du dictionnaire de la donnée, D1246)*

Ce que l'application fait, pour celui qui s'en sert — **« ce qui est
accessible à un utilisateur »** (D1246 : le dictionnaire de la donnée,
§4, dit l'exhaustivité et comble ce qu'elle ne dit pas) — **trois
matières** (D1121) : **les descriptions** (`title:`, `hint:`,
`description:` — ce qu'est chaque chose), **les enchaînements** (le
menu et ses parcours — D189/D193, les états et leurs passages — D422,
les automatismes) et **les opérations** (les verbes et ce qu'ils font).
**Les libellés remplacent les noms, la langue de l'utilisateur remplace
celle du modèle** ; ni type, ni stockage, ni formule — ce qu'un champ
*est*, pas comment il se calcule. **Une partie s'intègre à l'expérience
utilisateur** (D1121) : les masques (§7), les aides en place — la
documentation lue à part et l'aide lue en place sont la même matière.

**L'exemple de référence** (D1126) : la documentation fonctionnelle de
DSP Gestion, l'application de l'auteur, en HTML. Ce qu'elle montre, et
ce que j'en retiens *(mes lectures)* :

- **son plan** — Présentation (l'entreprise, l'application, ses
  modules, **le modèle de données complet en une image, une couleur par
  module**), Fonctionnalités, Architecture technique, Installation et
  configuration, Procédures, Plan de test, Road map, F.A.Q. ;
- **les fonctionnalités s'ouvrent sur ce qui est commun** à tous les
  modules — l'écran principal et ses bandeaux, l'état de la connexion,
  le changement de module, le journal, le profil, **la procédure
  d'import CSV** (le fichier, la vérification, la validation, la
  création / modification / suppression des seules lignes qui
  changent), les notes de version dans l'application, **le cycle de vie
  d'une donnée** (la suppression qui marque sans effacer) — puis **un
  chapitre par module**, avec ses indicateurs et **le sous-modèle de
  chaque domaine** (les fournisseurs et les plats, les menus, les
  clients, les commandes, les tournées) : les trois niveaux de §5,
  avant la lettre ;
- **l'application mène à sa documentation** : un « ? » au niveau du
  module, un « ? » au niveau de la fonctionnalité, chacun ouvrant la
  page du wiki qui lui correspond — la part intégrée de D1121 prend la
  forme d'une **adresse** : chaque module et chaque surface a sa page,
  atteignable depuis l'écran, le masque (§7) en est le résumé en place ;
- ce qui est commun à toutes les applications — l'écran, l'import, le
  cycle de vie — **est la documentation du socle** : c'est là que « la
  documentation technique de Syncytium » de D645 trouverait sa place
  dans celle de l'application (le point ouvert 11) ;
- **le plan de test** — des scénarios Gherkin par entité (étant donné /
  quand / alors), le premier étant l'accès à la documentation depuis
  l'écran — est **écarté** par l'auteur et **remplacé par des scénarios
  d'utilisation de l'application par des personas** (D1127, §22).

**Le plan** *(acquis — « la table me convient », D1189)* — sur le plan de
l'exemple de référence et la déclinaison du tiny, onze chapitres ; pour
chacun, d'où vient la matière (**écrit** = un texte complémentaire du
concepteur, D1156 ; **calculé** = la configuration ; **vivant** = les
données et les usages de l'instance, D1155/D1168) et le niveau de
lecture qu'il sert (D1138) :

| Le chapitre | Ce qu'il contient | La matière | Le niveau |
|---|---|---|---|
| 0. La couverture | en édition seulement : la page de garde, le cartouche, le filigrane d'une beta (D1142–D1145) ; dedans, la page d'accueil (`home:`, D1156) | calculé, écrit | — |
| 1. La présentation | **la générale** — l'entreprise, l'application, le schéma directeur (`pages: presentation`) ; puis les modules et ce que chacun sert (`title:`, `description:`), **la vue d'ensemble du modèle** (§5), le concepteur et le contact (D1153), **les notes de version** en langage d'usager (D1112) et ce qui change (§9) | écrit, puis calculé | l'ensemble |
| 2. Le socle | ce qui est commun à toute application Syncytium (le point ouvert 11, D645) : l'écran principal, la connexion et le profil, le changement de module, la recherche, les notifications, « mes droits », le cycle de vie d'une donnée (la désactivation D137, la réactivation D903), l'historique quand il est actif, l'export et l'import (§14), les documents produits, l'assistance (§25) — les textes génériques du catalogue (D1160), **bornés à ce que la version emploie** | calculé | l'ensemble |
| 3. Un chapitre par module | dans l'ordre du menu : le titre, la description, **la vue du module** (§5) ; puis **une section par entrée de menu — un écran, un rapport ou une action** (D1194), dans l'ordre du menu : **l'entité et sa description, la table de ses champs** — libellé, type en clair, obligation, aide, description, valeurs (D1232–D1233) —, **l'écran** qui les dispose — la matière du masque (§7) —, le cycle de vie de l'entité et de ses enfants avec les permis (D1195), les opérations — leurs transformations et leurs déclencheurs (D1196) —, les règles par des exemples (D1229) ; l'entité hors du menu n'y est pas ; à l'instance, les usages et les données vivantes | calculé, vivant | le module, le détail |
| 4. Les scénarios d'utilisation | par persona (§22) : la part générée des wizards, la part écrite ; **les actions qui traversent les modules s'y retrouvent**, avec le wizard (D1185) ; **le parcours guidé y est fondu** — le tour des écrans du persona en est le squelette (D1187) ; **les modes opératoires aussi** — la planche est la forme condensée d'un scénario, une à trois planches synthétiques qui montrent un enchaînement d'écrans et d'actions (§24, D1188) | calculé, écrit | le module |
| 5. La F.A.Q. | les questions répondues de l'assistance (§25) | vivant | le détail |
| 6. Les annexes | **les glossaires** — les termes du métier, puis les types (D1180, D1183) ; **le dictionnaire des données** par libellés (§15, D1183) ; le gabarit d'import de chaque entité (§14) | écrit, calculé | le détail |

- **Ce que l'utilisateur ne voit pas** n'y figure pas : la
  confidentialité et les droits filtrent la documentation comme ils
  filtrent l'écran (D334) ; le chapitre 3 ne décrit que ce que la
  version active (pas d'import documenté si rien ne s'importe).
- **La part intégrée** (D1121) : chaque module et chaque écran du
  chapitre 3 a son adresse ; le « ? » de l'écran y mène, le masque (§7)
  en est le résumé en place.
- **Le glossaire au survol** (D1184) : dans le rendu pour les
  utilisateurs, le survol d'un terme du glossaire affiche sa définition
  — l'usage dynamique ; **le survol n'est proposé que sur la première
  occurrence du mot trouvée dans la page** ; en édition, le glossaire
  reste une annexe.
- **L'édition par langue** : dedans, la langue du profil (D1144) ; en
  édition, celle de l'émetteur — une édition par langue ; un texte
  complémentaire sans une langue de la version est une erreur
  d'ingestion (D1474 — la même règle partout), la complétude ne compte
  que ce qui n'est décrit dans aucune langue ; **le catalogue
  d'une langue apportée** par le projet (D1465) ne relève pas de la
  complétude mais de l'ingestion : incomplet, la langue est refusée —
  strict, la commande donne la complétude (D1468).
- **Pas de chapitre des enchaînements entre modules** (D1185) : un lien
  qui traverse les modules — la promotion déclenchée d'ailleurs (D145),
  l'automatisme sur les données d'un autre module (D54), la
  notification — se raconte dans le chapitre du module qui le
  déclenche et dans celui qui le reçoit : **les enchaînements se
  suivent dans les deux sens, par des annotations et des références**
  (D1186) — à chaque bout, une ligne générée qui dit l'autre bout et
  l'adresse de sa page (un lien dedans et en HTML, le numéro de
  chapitre en édition imprimable) ; les actions transverses vécues se
  retrouvent dans les scénarios des personas et dans le wizard.
- **Le parcours guidé, fondu dans les personas, reste disponible à la
  demande** (D1187) : l'utilisateur qui le souhaite obtient le tour de
  ses écrans — tous ceux que ses droits lui ouvrent, module par module
  dans l'ordre du menu, chaque champ avec son aide — qui peut apporter
  plus d'éléments que le scénario d'un persona ; joué dans
  l'application (§19), pas un chapitre de l'édition (ma lecture).
- **Les trois niveaux** (D1138) : les chapitres 1 et 2 se lisent pour
  l'ensemble, le 3 pour le module puis l'écran, les annexes pour le
  détail d'un mot.

## 7. Les masques d'explication (D209) *(le rang 1, étape 3 — acquis, D1190–D1192)*

Acquis : à la **première consultation ou sur sollicitation** d'une
surface — liste, formulaire, widget de résumé, widget de synthèse —, le
masque présente **la description de la surface** et **reprend les
descriptions des champs affichés** (D124) ; les descriptions déclarées
sont l'aide en ligne, sans rédaction séparée. La première consultation
se mémorise au profil (l'interprétation de D209). Le `hint:` (D840) est
l'aide courte, au « (?) » du champ, sur les trois écrans (D262).

**Acquis (D1190–D1192)** :

- **le masque est la documentation fonctionnelle de l'écran, servie en
  place** — même matière que le chapitre 3 de §6, même langue, mêmes
  droits, rien n'est rédigé deux fois (D1190) ; **un groupement de
  champs** (la `section`, D489) qui demande une explication la reçoit
  **dans la description de l'écran**, et l'édition la porte sur le
  groupement (ma lecture de la forme : une partie titrée du nom de la
  section s'attache à elle) ;
- **ce que le masque montre** (D1191) : la description de la surface ;
  pour chaque champ qui en a, **son `hint:` au masque, sa `description:`
  au détail** ; un champ sans l'un ni l'autre **n'y est pas — son nom
  suffit à lui-même** ; **et la `description:` de tout composant
  graphique entre au masque** (D1193) — le kpi, le graphique, le
  widget, la section, le bouton d'une opération, comme le champ ; **une
  surface sans description a son masque par défaut, construit de la
  définition de l'entité** — la description de l'entité et celles de ses
  champs — et le concepteur le surcharge « si la mise en forme doit être
  adaptée ou personnalisée selon les usages » (D1484, qui amende ma
  conséquence « pas de masque ») ; la complétude (§20) ne compte pas la
  surface sans description, elle continue de compter le champ sans
  aucune aide — « il reste » (D1199) ;
- **le « ? » de l'écran** fait trois choses (D1192) : il montre le
  masque, il mène à la page de l'écran dans la documentation (D1121),
  il porte l'assistance — les questions répondues de l'écran et « poser
  une question » (§25, D1132) ;
- **le glossaire** se lit au survol dans le masque comme dans la page
  — la première occurrence du terme (D1184).

## 8. La troisième source — les données (D334) *(le rang 2, étape 5 — acquis, D1287–D1290)*

La documentation **exploite les données enregistrées** pour dire
l'usage. Elle ne vit qu'**avec l'instance** : une documentation
générée au dépôt, sans base, n'a pas cette part ; la documentation
servie par l'application l'a — **sur demande** (D1216), calculée à
l'instant, rien ne se stocke (D38, D736) ; dans une édition, **la
photographie à la date de l'édition**, la date au cartouche (D1288).
**Ce qu'elle extrait, ce sont les données que le lecteur a le droit de
consulter** (D1248–D1249) : un champ protégé ne montre rien à qui ne
peut le lire. Sa place : le chapitre 5.3 du dictionnaire (D1265) et la
section de chaque champ (D1283).

**Les indicateurs** (D1287). Pour tout champ : le nombre de valeurs
renseignées et la part de vides, **la diversité représentative** (D46 —
un champ constant, candidat au retrait), la date de dernière écriture.
Puis, par famille de type :

| La famille | Les indicateurs |
|---|---|
| `enum`, `boolean` | la répartition par valeur ; **les valeurs jamais employées** (D48) |
| `text` et dérivés | la longueur minimale, maximale, moyenne, rapportée à la borne déclarée |
| `integer`, `decimal`, `amount`, `measure`, `percentage` | le minimum, le maximum, la moyenne ; la plage occupée rapportée au domaine (D48 — un domaine surdimensionné, à resserrer) |
| `date`, `time`, `datetime`, `period`, `duration` | la plage ; la répartition par année ou par mois |
| la référence | le nombre de cibles distinctes ; la part de références sans cible permise |
| la composition, la liste, l'association | le nombre moyen d'éléments |
| `file`, `image` | le nombre, la taille totale |
| le calculé | les indicateurs de son type |

**Les valeurs et leur fréquence** (D1287) : « si la diversité des
valeurs est importante », les agrégats seuls ; « si la diversité est
faible ou si quelques valeurs représentent une grande majorité », **les
valeurs et leur fréquence s'affichent** — pour tout type, le texte
compris, la référence par son visage. **Le seuil suit la courbe de
Pareto** (D1290 — rangée dans la télémétrie,
[telemetry.md](telemetry.md)) : les valeurs s'affichent quand 20 % d'entre elles
représentent 80 % des lignes ; les deux nombres en réglage global
de l'application (D1291) — `application: { telemetry: { values:
pareto[80/20] } }` ; la diversité faible, lue au ratio de D46, les montre
de même.

**Pour l'entité** : le volume ; les créations, les modifications et
**les suppressions — Syncytium fait du soft delete** (D141) — par
période ; la répartition par état quand elle en a un ; la part
d'enregistrements historisés ; les compteurs de lecture et d'écriture
(D39).

**Qui livre quoi** (D1288) : **le hook de type livre ses indicateurs**
comme il livre sa forme en clair — une clause de son contrat
([hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks), [05-types.md](syncytium/02-modele/05-types.md), l'étape 9) ;
[telemetry.md](telemetry.md) porte la liste, le dictionnaire la
consomme ; le tableau de bord « telemetry » du module d'administration
(D736) montre les mêmes chiffres, à sa manière. Cette source nourrit
aussi la pièce §23 — la supervision des usages, les contrôles, les
optimisations.

## 9. Les écarts entre versions (D1112) *(le rang 2, étape 3 — acquis, D1281–D1286 ; rendus à l'élément, D1257)*

**Syncytium calcule les écarts et les présente ; le concepteur ne les
décrit pas** (D1112) — la description d'un champ dit ce qu'il est,
jamais ce qui a changé ; les notes de version disent le sens
fonctionnel ; le renommage se déclare par `from:` (D1111), seule
déclaration fiable (D4).

**Ce qui compte comme écart** (D1281) : **ce qui touche la donnée** —
l'existence (ajouté, supprimé, déprécié avec son remplacement, D650), le
nom (`from:`), le type et ses facettes, l'obligation, le défaut,
l'identité, la confidentialité et le `rgpd:`, le groupe, les
validations, les états. **Ni les calculés et leurs formules**, « puisque
[le calculé] exploite la donnée », **ni les opérations et les droits**,
qui « conditionnent leurs transformations », **ni les textes**. *Ma
lecture* : un calculé est au dictionnaire par sa formule courante, sans
histoire ; les opérations et les droits se lisent à l'usage (§4, la
partie 5), sans histoire.

**La documentation décrit la version dans son état ; l'historique
porte sur l'écart de cette version avec les versions antérieures, et
les évolutions à venir se précisent aussi** (D1284–D1285 : « C'est
important pour le technicien qui doit préparer l'évolution de l'appel
des API ») — *ma lecture* : à venir = ce que la ou les beta au-dessus
de cette version dans la chaîne changent ; la documentation d'une
production dit ce que la beta va renommer, retyper, supprimer,
déprécier ; dans la section du champ, après l'historique, « à venir :
1.0.0.1 (beta) — renommé en `nom_court` » ; au chapitre de la version,
la liste des évolutions à venir. **Plusieurs beta** (D1286) : chaque
beta se compare à celle qui la précède, la première à la dernière
production ; la production dit « à venir » pour toutes, dans l'ordre ;
la plus élevée n'a pas d'« à venir ». **La version de référence** (D1282) : **une
beta se compare à la beta précédente si elle existe, sinon à la dernière
production ; la chaîne remonte toutes les beta et toutes les
productions.** Pour les versions
dépréciées, la documentation renvoie aux notes de version et **dit depuis
quelle version un champ existe** : un champ disparu en déprécié
n'apparaît pas, un champ apparu en déprécié porte la version de son
apparition, les autres modifications en déprécié ne se disent pas. *Ma
lecture* : chaque champ porte « depuis la version x », toujours ; les
écarts détaillés ne se calculent qu'entre versions actives.

**La forme** (D1283) : **pas dans la table, qui resterait trop dense —
une section par champ**, après la table de l'entité, « pour tracer son
historique, pour afficher le résultat de telemetry, pour fournir une
documentation plus détaillée quand cela est nécessaire, pour décrire les
opérations ... ». *Ma lecture, en proposition* : la table garde « depuis
la version x » en une colonne courte ; la section du champ porte, dans
l'ordre, la description détaillée, l'historique (les écarts par
version, avec le statut — D1257), les opérations qui l'écrivent et les
règles qui le lisent (l'écho de l'index 5.1), la télémétrie (D1216, à
l'instance) ; elle ne s'écrit que si l'un de ces éléments existe. Au
chapitre de la version (2.1), les notes écrites et la liste complète
calculée.

**L'exemple du cas 5**, entre la 1.0.0.0 (production) et la 1.0.0.1
(beta) : `tiers.nom_court` renommé depuis `abrege` (`from:`) ;
`tiers.langue` retypé, `text[..3]` devenu `enum` à quatre valeurs ;
`technique.article.commentaire` ajouté. Sans le `from:`, le calcul
aurait dit « `abrege` supprimé, `nom_court` ajouté ».

**Pour le technicien** — le consommateur de l'API (D1148 ; la lecture
confirmée, D1285) : la même liste, calculée une fois, **filtrée par
l'exposition** (D20), dit ce que son contrat perd ou gagne d'une version
publiée à la suivante — un champ renommé change une clé, un champ
retypé un format, un champ supprimé casse l'appel — et ce que la beta
prépare : le préavis de la dépréciation en trois temps (D650), le 426
sous la version minimale (D94) ; elle sert la documentation du
développeur, à son rang.

## 10. La documentation de l'API — le contrat du technicien *(le rang 5, étape 1 — acquis, D1393–D1402)*

D334 : « les techniciens de parties tierces — les consommateurs des
API, dont la documentation générée s'enrichit ». **Le contrat d'API est
documenté depuis le modèle, version par version** (D1026, D1123) ; sa
forme — le format standard de description, les langages des exemples —
relève des choix techniques (D1025, D1126). Ce que la documentation
contient est fixé ici.

**Le périmètre** (D1393) : le contrat de **chaque version publiée**
(D99), une par une — la production, et la beta, version active au sens
de D1124, dont le contrat porte le filigrane Beta (D1145) et dit
comment la solliciter, l'en-tête de surcharge appel par appel (D98,
D103) ; une dépréciée ou une interdite n'a que l'avis de D1124. Par
défaut, le technicien lit le contrat de **la version épinglée à son
compte** (D98), avec la liste des autres versions publiées et, pour
chacune, le lien vers son contrat et ses écarts. Le lecteur premier est
le technicien, un compte technique (D28) ; le concepteur lit aussi,
pour vérifier ce que sa configuration expose ; l'analyste (D1152) y
trouve l'édition machine.

**Une console interactive** (D1398 : « cette documentation doit être
interactive. Après une phase d'authentification et d'exemples de code
pour s'authentifier, le contrat s'expose. Les paramètres sont à
proposer (pour le compte de, ...). La documentation se met à jour en
fonction de ces paramètres. Pour chaque appel possible classé par
entité, une action/opération, le format des paramètres et la
description portée par les champs de l'entité ou des paramètres des
opérations, un exemple de lignes d'appel avec curl, python, ... (à voir
lors des choix techniques), et la possibilité de lancer la commande, de
récupérer le résultat et de l'afficher. ») — la console vit dans
l'application, servie au compte technique (D1348 ; le canal 6 de §21).
**La phase d'authentification** : la clé se saisit dans la console,
jamais stockée dans la documentation, avec les exemples de code pour
s'authentifier. **Les paramètres** : la version — l'épinglée ou la
surcharge par en-tête (D98) —, « pour le compte de » (D1396), la
langue, et **l'environnement, au choix parmi ceux que l'instance
porte** (D1399) ; à chaque changement, le contrat se recalcule (D1394).
**Chaque appel**, classé par entité : l'action ou l'opération, le
format de ses paramètres, la description portée par les champs de
l'entité ou par les paramètres de l'opération, un exemple en curl,
python, … (les langages aux choix techniques), et le bouton qui lance
la commande, récupère le résultat et l'affiche. **Lancer** exécute
l'appel réel, sous les droits du compte, journalisé (D62) — une
écriture demande confirmation ; sur l'environnement choisi, la sandbox
(D907) pour essayer sans risque. **Les valeurs d'exemple** : le
`placeholder:` du champ, celui du type, le défaut (D1307) ; jamais une
donnée de l'instance.

**Le chapitre en tête, commun à tous les contrats** (D1397 : « Un
chapitre en tête est très bien. Cela formalise les éléments qui sont
communs à tous les contrats exposés. ») : **s'authentifier** — le
porteur seul, jamais le cookie (D917) ; la clé du compte et sa
rotation, le « pour le compte de » et ce qu'il borne (D76, D107) ;
OAuth2 si l'environnement le déclare ; jamais une valeur, le contrat
dit le mécanisme et l'administrateur remet la clé ; **choisir sa
version** — l'épinglée, l'en-tête de surcharge, les versions publiées
qu'il peut viser, celles qu'il ne peut pas et pourquoi (D98, D99) ;
**les réponses d'erreur**, en table — 401 et 403, le porteur et les
droits ; 404 ; 422, la validation, avec le message des règles tel que
la configuration le rédige (D1105, D1106) ; **la version visée** (D1417–D1419) — une
production qui n'est plus la dernière **répond 200 avec le résultat et
les en-têtes de dépréciation**, `Deprecation` et `Link
rel="successor-version"`, sans `Sunset` (D742) — l'intention et l'acte
de D650 ; **426** avec la version à employer quand on cesse de servir,
sous la version minimale (D94) ; **410** quand la version a été
rejetée — interdite, retirée (D345) — ; **404** jamais déclarée ; 429 et `Retry-After`, le débit (D105) ; 202 et la ressource
de suivi (D24) ; **les limites** — le débit du compte et le périmètre de son
« pour le compte de », tels qu'ils valent pour le compte qui lit
(D1437) ; **la taille des lots et la pagination ne sont pas de la
responsabilité de l'appelant** (D1437 : « Syncytium va gérer cette
contrainte ») — un lot d'écriture dont la quantité est inférieure à la
taille du lot est traité ; au-delà, l'appel retourne un code qui dit
qu'une partie seulement a été traitée et la taille du lot à prendre en
compte par le client, qui reprend au suivant ; la règle écrite ici, en
tête ; le code de la réponse partielle au domaine 7 ; **l'esprit**
(D1438 : « Ici, je veux juste fournir les éléments qui peuvent aider un
développeur à gérer les lots indépendamment de ses choix » ; D1439 :
« Syncytium pose les contraintes et ce n'est pas le technicien qui
impose ses contraintes … une approche API qui prend bien en compte les
différents status ») — la contrainte est celle de Syncytium, le
technicien fait avec et traite les statuts de réponse ; **la
dépréciation** — l'intention, l'acte, le retrait (D650), portés par la
version et jamais par une date (D742), et où lire l'« à venir » ; les
origines autorisées (D918) et HTTPS (D919) relèvent de l'environnement,
le D.A.T. les dit. **Le compte est prévenu** (D1395 : « Le socle informe
le compte technique que les fonctions affichées peuvent être limitées
au périmètre auquel il a droit. Si une fonctionnalité est manquante,
mettre un petit asterix dans la documentation pour l'informer qu'il
faut contacter l'administrateur pour faire évoluer ses droits. ») —
l'avertissement en tête ; l'astérisque là où une fonction manque, la
note « contactez l'administrateur ».

**Le contrat par entité** (D1394 : « Le contrat par entité affiche
uniquement ce qui est autorisé au compte technique qui accède à cette
documentation. ») — ni les entités, ni les champs, ni les actes que ses
groupes (D196, D1172) et l'exposition (D20, D25) lui refusent, pas même
en négatif, l'astérisque excepté ; **« pour le compte de »** (D1396) :
« l'affichage du contrat dépend de l'intersection des droits du compte
précisé et du compte appelant » — ni plus que le compte technique, ni
plus que la personne. Une section par entité permise, dans cet ordre :
**les champs exposés** — les `public` seuls, par leur nom, le type en
clair tel qu'appliqué (D1160), l'obligation, le défaut, les valeurs
d'un énuméré, la `description:` ; les calculés en lecture seule (D21,
D102) ; **les opérations** — les actes du socle permis, puis les
opérations déclarées avec leur contrat, ce qu'elles lisent et écrivent,
leurs paramètres (le chapitre 4.3 du dictionnaire, D1242), leur mode,
synchrone ou asynchrone avec la ressource de suivi (D24), **et le md de
leur hook** (D778, D1402) — le mode d'emploi de l'appel ; **les
lectures** — l'unitaire, la liste, l'intégralité par curseur opaque
(D22, D100), les critères de recherche et de sélection que le modèle
déclare (D1292) ; **les écritures** — l'unitaire et le lot de
transactions, la remontée par transaction (D101) ; **les liens** — les
références et les associations vers les entités exposées, par leur
nom ; vers une entité non permise, le lien ne paraît pas.

**Les écarts pour le technicien** (D1401 ; D1285 — « important pour le
technicien qui doit préparer l'évolution de l'appel des API ») : **la
liste de §9, filtrée deux fois** — par l'exposition (D20) et par les
droits du compte qui lit (D1394) ; **au chapitre de la version**, en
tête — la version publiée précédente, le résumé par entité, puis le
détail, chaque écart disant ce qu'il fait à l'appel : une clé qui
change, un format qui change, un appel qui casse, une valeur nouvelle
possible ; **dans la section de l'entité**, l'écart en annotation à
côté du champ — « renommé depuis `abrege` en 1.0.0.1 » (D1123) ;
**l'« à venir »** sur la version épinglée — ce que la ou les beta
au-dessus changeront pour ce contrat, dans l'ordre (D1286), avec le
préavis de la dépréciation (D650), et la bascule sur la beta par le
paramètre de version pour essayer l'appel futur (D1399) ; **le
changement des paramètres d'une opération déclarée est un écart à
présenter** (D1401 : « le changement de paramètres est un écart à
présenter ») — un écart du contrat, calculé sur le contrat de
l'opération, que D1281 ne compte pas parmi les écarts de la donnée.

**Où le contrat se lit** (D1402), trois lieux, tous aux droits du
compte technique : **la console**, dans l'application, le lieu premier
— le canal 6 de §21 ; **l'édition non interactive**, le canal 3 —
produite pour un compte et son « pour le compte de » (D1400 : « L'édition
non interactive garde le même contenu, les exemples compris à la vue du
compte technique et du "pour le compte de" »), jamais en général, HTML
ou PDF, le cartouche et le filigrane (D1142, D1145) ; le concepteur
peut la produire au dépôt par `syncytium document` (D1167) en nommant
le compte ; **l'édition machine**, le canal 7 — la même description
dans un format standard de description d'API, pour un outil : le client
qui génère le code d'appel, le testeur, l'IA qui écrit le programme du
technicien, le portail d'un partenaire ; même filtre que la console,
sans le lancement. L'une se lit, l'autre se branche (D1165).

**Ce qui s'écrit** (D1402) : rien de nouveau. La `description:` de
l'entité, du champ, de l'opération et de ses paramètres sert telle
quelle ; le `hint:` et le `title:` (D1120) sont pour l'utilisateur et ne
paraissent pas ; les noms sont ceux de la configuration (D335) ; le
`placeholder:` donne les valeurs d'exemple ; le md du hook (D778) est
montré ; la complétude (§20) ne compte rien de plus.

## 11. Les formats et le support *(le rang 0, étape 7 — acquis, D1165–D1166)*

- **Le format dépend de l'architecture technique et des modes de
  rendu** (D1126) : il se fixe au domaine 7. Ce document retient le
  principe de **trois éditions d'une même matière** — *lisible* (la
  page servie dans l'application, le Markdown et l'HTML au dépôt —
  D630 ; l'exemple de référence est en HTML, §6), *imprimable* (le PDF,
  l'A4 des planches — D53/D187, D1129), *machine* (le JSON ou le YAML
  pour la BI et l'IA — le rang 2) ; un seul assemblage (§13), plusieurs
  rendus ; les diagrammes suivent (§5 — le texte dans le Markdown,
  l'image ailleurs).
- **Deux moments** (D1157) : *au dépôt* — depuis la configuration
  seule, par une commande, le résultat en fichiers (la documentation se
  diffe et se versionne avec le dépôt du client — D336), les chapitres
  de l'instance vides ; *dans l'application* — servie par l'instance,
  sous les droits du lecteur, enrichie des données (§8, D1155), comme
  une surface du socle (le patron de `_migration[suivi]` — D1029).
- **Les langues** (D1144, D1160–D1163) : celui qui lit dedans lit dans
  la langue de son profil ; une édition se construit dans la langue de
  l'émetteur ; les intitulés du moteur viennent du catalogue de chaque
  langue.
- **Les descriptions sont en Markdown** (D1102 — les tableaux des
  codes), les textes complémentaires aussi (D1156) ; `label:`, `hint:`,
  `placeholder:` en texte simple.
- **Le Markdown est le format que livrent les composants et le rendu
  humain** (D1165) ; les formats des interlocuteurs en sont des
  conversions. **L'édition machine ne passe pas par la facette** : elle
  fournit un YAML ou un JSON à partir des informations internes du
  moteur et des items de configuration — **l'annexe A du dictionnaire
  de la donnée, la configuration dépliée** (D1245, §4).
- **L'imprimable — acquis** (D1165–D1166) : **les éditions se
  construisent par les reports, le `template`** (l'option 2 — D1143 :
  la page de garde, l'en-tête, le pied et le format décrits avec le
  langage des rapports ; D562 : le `paragraph` en mustache et markdown,
  qui accueille tel quel le fragment Markdown d'un composant ; D483 :
  le viewer à la volée ; D564 : le même template rendu à l'écran, en
  PDF, en mail) ; **le template intègre la table des matières, les
  en-têtes, les pieds de page, la pagination et la couverture ; les
  diagrammes en image et les copies d'écran s'y ajoutent bien**
  (D1166). **Au dépôt, le Markdown converti en PDF avec des marqueurs**
  (l'option 1 — le canal 2), où le Markdown reste le livrable et le PDF
  une commodité. Le rendu des diagrammes en image attend le domaine 7.

## 12. `documentation.yml` — la personnalisation (D1090, D1164) *(le rang 0, étape 5 — acquis)*

**Acquis** : la génération est portée par Syncytium par défaut, sans
configuration ; `documentation.yml` ne vient que pour la personnaliser
(D1090) ; le tiny n'en a pas. Ce que la séance a décidé depuis se
range en **trois lieux, selon ce qui varie** (D1164 — « les trois
lieux me conviennent, gardons les clés proposées » ; le reste se
complète au fur et à mesure) :

**Au projet** (`syncytium.yml`) — ce qui vaut pour toute l'application,
hors des versions : `visibility:` (D1151), la page d'accueil, globale
(D1156), le concepteur nommé (D1153) :

```yaml
# syncytium.yml (en proposition)
visibility: promotional          # public | private | promotional (D1151)
home: ~{home.md}                 # la page d'accueil, globale — hors des versions (D1156)
author: Aymeric Lesert           # celui qui a conçu l'application (D1153)
contact: evolutions@example.org  # le contact des demandes d'évolution (D1153)
accessibility: ~{documentation/accessibility.md}   # la déclaration d'accessibilité, un texte du concepteur par langue (D1341)
skill: ~{documentation/skill.md}   # le complément de la skill du core, par langue — jamais un remplacement (D1409, D1410) ;
                                   #   toutes les langues de la version, sinon l'erreur d'ingestion (D1472, D1474)
glossary:                        # le glossaire des termes du métier (D1180 ; la clé validée, D1219) ; à plusieurs langues,
                                 #   chaque terme — ses mots, sa définition — dans toutes les langues de la version (D1475)
  tiers: Toute personne ou société en relation avec l'entreprise — client, fournisseur, prospect.
  article:                       # un terme = une liste de mots, singulier et pluriel (D1197 ; `words:` validé, D1219)
    words: [article, articles]
    description: Ce que l'entreprise achète, fabrique ou vend — une référence, pas une pièce.
```

**Au module** — le quatrième lieu (D1180) : les termes propres au
module, par la clé `documentation:` de son fichier :

```yaml
# modules/stock/documentation.yml (en proposition)
glossary:
  lot: Une quantité d'un article reçue ou fabriquée en une fois, suivie sous un même numéro.
regulation: ~{documentation/regulation.md}   # les obligations du secteur, un texte par langue — au module ou à l'entité (D1342)
```

**À la version** — ce qui est versionné avec la configuration (D1156) :
les gabarits des éditions, les pages ajoutées, les scénarios (D1202) ;
**la clé `documentation:` de `version.yml` référence le fichier**
(acquise, D1219 — le véhicule et la banque l'emploient) :

```yaml
# versions/production/v1.0.0.0/documentation.yml (en proposition)
templates:                       # les gabarits des éditions (D1143) — le formalisme du template
  edition: ~{documentation/edition.yml}     # la page de garde, le cartouche (D1142), le filigrane de la beta (D1145)
  planche: ~{documentation/planche.yml}     # A4 paysage, le gabarit des modes opératoires (§24)
pages:                           # les pages ajoutées — Markdown, par langue (§2 b)
  presentation: ~{documentation/presentation.md}   # l'entreprise, l'application, le schéma directeur
  support: ~{documentation/support.md}             # qui répond, dans quels délais (8)
  promotional:                     # le plan de la promotionnelle (D1499) — absent, la structure par défaut (D1498)
    - { title: Pourquoi, text: ~{documentation/promotional/pourquoi.md} }   # un texte, un md par langue
    - { title: Le stock en un coup d'œil, screen: stock[tableau_de_bord] }  # un écran — une vue mise en promotionnelle
    - { title: Pour la logistique, persona: logistique }                   # un persona et ses scénarios
```

**Une vue en promotionnelle** (D1499) : une surface marquée
`promotional: true` (*en proposition*) **peut faire partie de la
promotion** — elle entre dans la structure par défaut, sous le persona
de son groupe — ; la marque **ne dit ni son ordre ni la composition**,
qui viennent du plan `pages: promotional:` quand le concepteur en
propose un ; **un plan qui cite une vue non marquée est une erreur
d'ingestion** (D1500) — la marque offre, le plan ordonne parmi
l'offert.

*(Un bloc `sections:` — retenir ou écarter des chapitres par
documentation — a été proposé puis retiré (D1164) : les droits et
`visibility:` écartent déjà ce qui doit l'être ; il reviendra si une
déclinaison en montre le besoin.)*

**À l'environnement** — ce qui dépend de lui (D342/D1090) : où les
fichiers vont, ce qui se notifie, ce qui se publie ; la clé
`documentation:` de `production.yml` référence le fichier :

```yaml
# environments/production/documentation.yml (D1167, en proposition)
output:
  directory: ${SYNCYTIUM_DOCUMENTATION_DIRECTORY}   # les fichiers du dépôt (le canal 2)
  formats: [markdown, pdf]                          # la forme au domaine 7 (D1126)
notify:                          # les notifications de la documentation — le mécanisme de D108/D397, de nouveaux déclencheurs
  - { when: release, what: [notes, changes], to: [direction], by: [mail] }       # une version promue en production
  - { when: beta, what: [completeness], to: [administrators], by: [notification, mail] }   # une version déposée en beta
publish:
  api: true                      # l'édition HTML de l'API, servie aux techniciens (le canal 6)
```

**Les déclencheurs et les contenus de `notify:`** (D1167) — *en
proposition* : `when: release` — une version promue en production ;
`when: beta` — une version déposée en beta, pour la vérifier ; `every:`
— une période. Les contenus : `notes` — les notes de version (D1112) ;
`changes` — ce qui change, calculé (§9) ; `completeness` — **le
rapport de complétude de la documentation** (§20) : ce que le
concepteur n'a pas décrit — les entités sans description, les champs
sans aide, les énumérés sans libellé, les opérations et les hooks
sans description, les surfaces sans masque, les champs nominatifs sans
`rgpd:` — avec un taux par module ; envoyé à l'ingestion d'une version,
il dit ce qui manque avant la promotion. **Les usages ne se notifient
pas : ils s'intègrent dans la documentation** des entités, des modules,
des écrans, des rapports… à la consultation, comme les données dans
celle des champs et les volumes dans celle des entités (D1168, D1155) ;
la synthèse périodique de la télémétrie (D44/D738) reste l'affaire de
la télémétrie.

*Rien n'est obligatoire* : sans ces fichiers, Syncytium génère tout
avec ses défauts — le gabarit par défaut (D1143), la page de
présentation (D1150), aucune diffusion. **Le gabarit par défaut** porte
le cartouche de D1142 — le numéro de version, la date et l'auteur de
l'édition, tirés de l'entité « contexte » (D254, où la version et la
date s'ajoutent) — et le filigrane de la beta (D1145), « Beta
vx.y.z.w » par défaut, personnalisable ou absent ; le concepteur le
remplace ou le complète (la page de garde au logo de `resources/`, un
avertissement de confidentialité en pied) ; le format est la dimension
de page du template — A4 portrait pour les documentations, A4 paysage
pour les planches.

Ce qui manque se complétera au fur et à mesure des rangs (D1164).

## 13. La méthode — les composants portent la documentation, Syncytium assemble (D1158–D1159) *(le rang 0, étape 3 — acquis)*

**« La documentation est portée dans tous les composants. Chaque type
de composant définira sa déclinaison dans les différents types de
document. Syncytium assemblera les éléments pour construire les types
de document. »** — et, dans la foulée : **« La documentation est donc
une facette des composants. »** (l'auteur, le 09/10/2026 — D1158). La
charge de travail est acceptée telle quelle ; en avançant, des règles
et des implémentations se généraliseront.

*Quatre règles (D1159 — « les quatre règles tiennent, la matrice est le bon instrument ») :*

1. **Chaque composant porte sa documentation.** Le composant est tout
   élément de configuration — le projet, l'environnement, la version,
   le module, l'entité, le champ et son type, la surface (la liste, le
   formulaire, le wizard, le template, le widget, le tableau de bord),
   l'opération, le groupe, le connecteur, le hook, la source et la
   règle de reprise — et tout élément du socle (les modules internes,
   l'assistance, l'écran commun). Il porte ses propriétés
   documentaires (`title:`, `hint:`, `description:`… — §2 a), ses
   fichiers complémentaires (§2 b) et ce que les données en disent
   (§2 c, D1155) : D810 — « description partout » — et D645 —
   « describe partout » — disaient déjà la chose. **La documentation
   est une facette du composant**, au même titre que l'affichage, le
   stockage, l'API ou la validation (D120, D1012) : chaque type de
   composant la déclare comme il déclare ses autres facettes — une
   rubrique de sa fiche. **Cette facette repose sur les codes et le
   fonctionnement de D1160** (D1161) : ce qu'un composant dit de
   lui-même dans un document est fait de ses propriétés documentaires
   (les textes du concepteur), de ce que les données en disent, et
   **d'items génériques, codifiés et uniques**, résolus dans la langue
   du lecteur par le catalogue du moteur. *Mes lectures* : la rubrique
   « La documentation » de chaque fiche énumère ses codes
   (`entity.identity`, `field.required`, `wizard.step`…) ; le catalogue
   se range par type de composant. **Deux niveaux pour les langues
   d'un composant ajouté** (D1162) : **un composant ajouté à Syncytium
   pour Syncytium porte toutes les langues du moteur, sinon c'est une
   erreur** — c'est un prérequis ; **un composant ajouté par un
   concepteur** (un hook, un type, un composant personnalisé — D452)
   **ne porte que les langues de sa version** (D1101) — une application
   en français seul n'a pas à traduire ses composants. **Le catalogue
   est en couches** (D1163) : une application est un assemblage
   d'applications ou de modules qui peuvent inclure des hooks divers ;
   **chaque hook porte ses langues** ; **l'application reprend les
   langues existantes, les surcharge ou en ajoute** ; **un hook qui n'a
   pas la ou les langues attendues — celles de la version — est une
   erreur d'ingestion, et c'est au concepteur de compléter**, dans sa
   configuration. *Ma lecture* : le plus proche l'emporte (la cascade
   D359) — l'item de l'application sur celui du hook, celui du hook sur
   celui du moteur ; la surcharge ne change que le texte, jamais le
   code.
2. **Chaque type de composant définit sa déclinaison dans chaque type
   de document.** La matrice **types de composants × neuf
   documentations** : chaque cellule dit ce que le composant apporte à
   ce document, à quel niveau de lecture (D1138), pour quels lecteurs
   (§3), ce qu'il demande au concepteur et ce qu'il tire de
   l'instance. **La cellule se spécifie dans l'artefact du
   composant** — une rubrique « La documentation » dans
   [entity.md](syncytium/02-modele/02-entite.md), [05-types.md](syncytium/02-modele/05-types.md) (type par type),
   [les composants](syncytium/04-composants/README.md) (fiche par fiche), [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks),
   [connectors.md](syncytium/05-connecteurs/README.md), [mapping.md](syncytium/08-migration/README.md),
   [rights.md](syncytium/07-securite/README.md), [l'administration et l'exploitation](syncytium/10-administration/README.md),
   [le module `_migration`](syncytium/10-administration/09-migration.md) — ; documentation.md garde les principes
   et la matrice d'ensemble.
3. **Syncytium assemble.** Chaque type de document a son plan (§4, §6,
   les pièces §14–§25, les sections à naître) : l'ordre dans lequel les
   fragments des composants s'assemblent — en suivant la structure de
   la configuration (le projet, ses environnements, ses versions, leurs
   modules, leurs entités, leurs champs), les droits du lecteur (§3) et
   le niveau demandé (D1138) ; les fichiers complémentaires s'insèrent
   là où la configuration les référence (D1156) ; le gabarit de
   l'édition habille le tout (D1143).
4. **Les déclinaisons par l'exemple vérifient.** Le tiny porte la
   déclinaison complète (`usecases/01_tiny.md`, « La documentation
   générée ») ; les rangs du plan désignent l'exemple qui éprouve
   chaque documentation (le véhicule, la banque, l'entrepôt) ; la
   déclinaison vit dans la maison du cas, en Markdown (D1126), rien
   dans `examples/` (D1082) ; chaque frottement devient une décision ;
   la déclinaison est reprise à chaque décision qui la touche.

**La matrice, en esquisse** — les lignes sont les types de composants,
les colonnes les neuf documentations ; chaque cellule renvoie à la
rubrique qui la spécifie. Trois lignes, pour la forme :

| Le composant | 1 Fonctionnelle | 2 Information | 3 Développeur | 4 D.A.T. | 5 Réglementation | 6 Promotionnelle | 7 Maintenance | 8 Projet | 9 Exploitation |
|---|---|---|---|---|---|---|---|---|---|
| l'entité | la section de son entrée de menu : son titre, sa description, son écran, son cycle de vie et ses permis, ses opérations (D1194–D1196) ; hors du menu, rien ici | sa sous-section au chapitre 2.2 (D1252) : la description, les identités, le visage, l'historisation, le `rgpd:`, la table des champs par groupe, les règles, les évolutions ; les trois vues ; sa table au chapitre 3 avec ses index et ses partitions (D1292–D1293) ; qui la référence à l'index 5.1 ; ses droits à la matrice 5.2 ; ses données au 5.3 (D1287) | sa section du contrat si le compte peut l'atteindre (D1394) : les champs `public`, les actes permis, les lectures et les écritures, les liens, les exemples ; ses écarts filtrés (D1401) | rien de propre ; ses champs `rgpd:` marquent le flux qui les emporte (D1426) ; ses volumes au dimensionnement (D1430) | le stockage de ses champs `rgpd:`, son module soumis ; ses actes du socle et ses opérations comme traitements, son wizard comme suite (D1317–D1318) ; son bloc `rgpd:` (D1325) ; son état pour la limitation ; sa rétention par `rgpd.anonymize` (D1334) | son titre dans le modèle d'ensemble en image (D1498) | ses lectures et ses écritures, ses lignes, ses validations en échec, ses volumes (D1489–D1490) | ses écarts dans « ce qui change » de la page des versions (§9) ; l'enregistrement cité par un ticket (D1364) | rien de propre ; la restauration d'un enregistrement (D171) est une fiche ; ses volumes pèsent sur la charge (D1453) |
| le champ | son libellé, son aide ; le masque ; **à quoi il sert** — ses emplois en langage d'usager (D1198) | sa ligne par groupe : le type en clair tel qu'appliqué, le libellé, l'obligation, le défaut, le niveau de confidentialité, « depuis la version x » ; **sa section** (D1283) : la description, l'historique et l'à venir (D1285), les opérations et les règles qui le touchent (D1198), la télémétrie (D1287) ; sa colonne au chapitre 3, l'index que son `searchable:` ou son identité lui vaut (D1292), la partition qu'il porte (D1293) | exposé s'il est `public` (D20), par son nom, le type en clair, le format de la valeur ; un écart du contrat quand il change | `rgpd:` signalé sur le flux ; rien d'autre | son marquage `rgpd:` — `personal`, `sensitive`, `consent`, `identity` (D695, D1332) —, par lui-même ou par son type ; son niveau de confidentialité, son audit (D703), sa rétention calculée, les traitements qui le touchent ; `identity`, le point de départ de `rgpd.extract` | son `placeholder:` peuple les écrans rendus sans donnée (D1498) | sa diversité, ses valeurs inemployées ; « candidat au retrait », pour l'administrateur (D1489, D1492) | ajouté, renommé, retypé, supprimé — « ce qui change » (D1347) | rien |
| le type personnalisé (D1179) | son entrée au glossaire : titre, sens, contraintes en clair | sa forme en clair tel qu'appliqué, sa déclinaison, ses indicateurs, son exemple (D1301) ; les modes de recherche qu'il admet, origines des index (D1292) ; son entrée à l'annexe B | sa fiche à l'inventaire (D1406) et l'entrée de la référence pour en écrire un (D1408) ; la forme de ses valeurs dans les appels et le gabarit | rien — sa forme native au dictionnaire | le marquage qu'il porte (D1178) — `personal`, `sensitive`, `consent`, `identity` —, hérité par tout champ qui l'emploie ; le registre se lit par type puis par champ | — | ses valeurs inemployées, le domaine à resserrer (D48) | un champ retypé — « ce qui change » | rien ; les chiffrants à la rotation des clés (D730) |
| le wizard | le scénario, la planche, le parcours guidé | — | une suite d'opérations : son contrat d'appel quand il est exposé ; à l'inventaire, les hooks qu'il enchaîne | rien | une suite d'opérations — un traitement du registre quand une étape touche un champ marqué (D1318, D1329) | un cas d'usage, par le scénario de son persona ; une vue marquée promotionnelle, le point clé (D1498–D1501) | sa fréquence d'emploi, jamais ouvert (D1489) | son bloc `assistance:` (D1372) ; le « ? » — la documentation, un ticket, une question, la recherche (D1366, D1371) | rien |

**La matrice se remplit rang par rang** (D1159) : chaque rang du plan
(le contexte, partie 5) spécifie la colonne de sa documentation pour
tous les types de composants, dans leurs artefacts ; la matrice
d'ensemble, ici, en tient le sommaire.

**L'IA — deux parties** (D1169, ouverte par D1222–D1223) :

- **construire ou améliorer une application** (D1222 — « en utilisant
  les consignes que le moteur Syncytium met à disposition - syntaxe de
  la configuration, consignes, règles, recommandations ») : Syncytium
  publie ce qu'une IA doit savoir pour écrire une configuration — *mes
  lectures* : la grammaire des clés, les règles d'ingestion, les
  recommandations d'écriture, les exemples, en forme lisible par la
  machine, livrés avec le moteur ; **la maison : la documentation du
  développeur, sous la forme d'une skill** (D1224) — le paquet de
  consignes qu'une IA charge ; le cas 7 (D1023) devait en être
  l'épreuve — abandonné, D1518 ;
- **générer la documentation** (D1223, D1225) : « la documentation
  générée à chaque sollicitation avec un minimum de consigne » est
  **instable** ; **Syncytium la génère de façon prévisible —
  déterministe —, par une génération structurée, à la demande** : pas
  besoin de la générer à l'ingestion ; et **l'IA pour ce qu'elle sait
  bien faire, la rédaction** — **par la partie 1** (D1226 — « en
  s'appuyant sur la partie 1, nous pouvons compléter les éléments de la
  documentation dans la configuration pour générer la documentation.
  Par conséquent, la partie 2 reste déterministe et générée par le
  moteur de Syncytium sans IA ») : l'IA, armée de la skill, écrit et
  complète la configuration — les descriptions, les aides, les titres,
  les textes complémentaires, les scénarios — que le concepteur relit
  et commet ; **le moteur génère sans IA** ; le connecteur `llm` (D957)
  garde le chat. **La note D1169 est close** ; les six garde-fous
  ci-dessous, écrits pour une IA dans le moteur, sont sans objet — ce
  que l'IA écrit passe par le dépôt et la relecture du concepteur, et
  la complétude (§20) reste la mesure.

**La note d'origine, pour mémoire : l'IA pour rédiger la documentation lisible**
(D1169 — « ajoute la possibilité d'utiliser un moteur d'IA pour générer
la documentation lisible par un humain depuis les données techniques »
— close par D1226).
La génération mécanique livre des tables, des listes, des diagrammes ;
un moteur d'IA — le connecteur `llm` de D957 — saurait en tirer de la
prose : la documentation générale d'un module, le parcours guidé (§19),
le récit d'un scénario (§22), un premier jet des notes de version
depuis les écarts (§9), la plaquette, les traductions des textes libres,
des réponses proposées dans l'assistance (§25). *Mes six garde-fous, en
proposition* : **jamais en direct** — l'IA rédige une fois, au dépôt,
et son texte entre dans la configuration comme un fichier
complémentaire versionné (D1122, D1156), Syncytium restant une
fonction pure de la configuration (D645) ; **depuis l'édition machine
seule** (D1165), avec la consigne de ne dire que ce que le modèle dit,
et **relu par un humain** avant publication — la complétude (§20)
signale un texte généré non relu ; **rien de confidentiel** — ni les
secrets (D944), ni les données ni les usages de l'instance (D1155), le
transfert au registre, un projet `private` n'envoie rien ; **jamais
indispensable** — la génération sans IA est complète, le connecteur
peut manquer (D959) ; **pas les items du moteur** (D1160), seulement
les textes libres, les traductions en brouillons à relire ; **tracé** —
le texte généré porte le modèle, la date, l'état de relecture ; le
cartouche d'une édition reste signé d'un humain (D1142).

## 14. L'export et l'import *(le rang 1 — acquis, D1211)*

L'import est un écran du module, réservé au responsable métier ou à
l'administrateur (D211) ; il prend des fichiers CSV, un par entité, en
tout-ou-rien après un dry-run, avec un rapport cellule par cellule
(D234, D120) — **et l'Excel, l'ODS… : le CSV est le format pivot, un
classeur regroupe des onglets dont chacun peut être un fichier CSV, une
entité par onglet** (D1412) ; l'export est une fonction de la liste, CSV ou
Excel, dans la facette d'affichage (D187/D120). La documentation
**génère, pour chaque entité importable, le gabarit du fichier
attendu** (D1211) :

- **un gabarit par entité et par langue** — les en-têtes sont les
  libellés des champs dans la langue de l'opérateur (D236), **ou les
  noms de la configuration : l'import accepte les deux** (D1414) ; il se lit
  dans les annexes de la fonctionnelle (le chapitre 7, D1183) et se
  télécharge depuis l'écran d'import ;
- **ses colonnes** — les champs saisissables seuls (ni calculés, ni
  fichiers, ni communications — D236) ; pour chacune : le type en
  clair, le masque, l'obligation, les valeurs permises d'un énuméré par
  leur libellé, **la valeur par défaut**, et la clé de rapprochement —
  les champs de l'identité (D1035 ; avec `identities:`, toutes citées,
  la première complète rapproche — D1171) ;
- **la ligne d'exemple** — les `placeholder:` des champs, **et la valeur
  par défaut du champ quand le placeholder manque** ; sans l'un ni
  l'autre, la cellule reste vide, la complétude ne le compte pas ;
- **la procédure**, calculée — l'écran du module, les deux modes (D235
  : le remplacement, avec le classement créé / modifié / inchangé /
  supprimé et la confirmation ; le complément), le dry-run, le rapport
  cellule par cellule, le tout-ou-rien, la correction à la source ;
- **l'export miroir** (D237) — le fichier ré-importable ; le gabarit est
  sa mise en page : « exporter, corriger au tableur, réimporter en
  remplacement ».

## 15. Le dictionnaire des données *(le rang 1 — acquis, D1212–D1217 ; au rang 2, il est le document entier de l'information — « Le dictionnaire de la donnée », D1243, §4)*

**Deux glossaires ouvrent le dictionnaire** (D1180 — « nous distinguons
le glossaire des types, et le glossaire des termes » ; **le glossaire
comme le dictionnaire sont des annexes** de la documentation
fonctionnelle, D1183 ; dans l'application, le terme se lit au survol de
sa première occurrence dans la page, D1184) : **le glossaire
des termes**, écrit par le concepteur — la liste des termes du métier
et leur définition, dans `documentation.yml` du projet (pour toute
l'application) ou du module (pour les siens) : la clé `glossary:` (§12
— mes lectures : un terme = une clé, sa définition par langue en
Markdown ; le module ajoute aux termes du projet, le même terme deux
fois = une surcharge signalée ; **la même règle que tout texte** : à
plusieurs langues, chaque terme porte toutes les langues de la
version, sinon l'erreur d'ingestion — D1475) ; **un terme est une liste de mots, le
singulier et le pluriel** (D1197 — `words:` en proposition :
`lot: { words: [lot, lots], description: … }`), et le survol reconnaît
chacune de ses formes ; **le glossaire des types**, calculé
(D1179 — « les types définis dans
une application [doivent être] disponibles dans un glossaire de la
documentation. Un glossaire doit faciliter le traitement sémantique du
document et l'utilisation de vocabulaire lié au métier ») : chaque type
personnalisé (les dérivés des settings, D359/D991, à tous les étages de
la cascade) par son `title:` et sa `description:` par langue, sa base,
ses facettes de sens (`rgpd:` D1178, la confidentialité), ses
contraintes en clair, et les champs qui l'emploient — les termes du
métier avant leurs emplois ; la complétude (§20) compte le type sans
description ; l'édition machine (D1165) et la documentation de
l'information l'exportent en premier, pour les traitements sémantiques
(le chat D957, l'assistant lecteur D1147). *Mes lectures.*

**Le dictionnaire des données — la définition** (D1212–D1215, les
mots de l'auteur) : **« un inventaire exhaustif »** des données,
**lisible, « sous forme de tableau »**, qui **« nécessite peu de
traduction »** ; il **inclut une représentation graphique** « pour
embrasser l'ensemble de l'application » ; il **« vient après en
exploitant la structure et les propriétés d'explication (placeholder,
hint, description, title, ...) »** ; il est **« construit par Syncytium
à partir d'informations qui sont fournies par chaque item »**, et
« les hooks de type devront être adaptés pour que cela s'intègre
parfaitement dans ce schéma ». Ni les entités, ni les états, ni les
opérations comme entrées d'un lexique : les données. *(Mon lexique
alphabétique du 05/10 est écarté.)*

**1. La représentation graphique, en trois vues** (D1213–D1214) :

| La vue | Ce qu'elle montre |
|---|---|
| **les modules et leurs liens** | une boîte par module ; la flèche dans le sens de la dépendance, un seul trait par sens, sans poids ; les associations dérivées font flèche aussi — les liens bidirectionnels (D1266) |
| **l'ensemble des entités de l'application** | toutes les entités de la version, par module, en diagramme de classes : **le nom du module, de l'entité et du champ seulement** ; les effets de style — **souligné** pour les identifiants, *italique* pour les champs calculés, « * » pour les champs sécurisés ou `rgpd:`, **gras** pour les champs servant de référence dans d'autres entités ; les listes — les associations, les compositions — **en liens** |
| **chaque module, en vue sélective** | « inspirée du global mais limitée aux items du module et à ses interactions » : toutes ses entités avec tous leurs champs ; les compositions et les associations en liens ; les entités liées des autres modules sans leurs champs (D1269) |

Aucun type au diagramme : la table le dit. *(Mes lectures : « sécurisé »
= une confidentialité au-dessus de `public` (D25) ou un `rgpd:` (D695) ;
« référencé » = la cible d'une référence (D396) ou d'une association
(D405) ; le trait d'une composition plein, celui d'une association
pointillé — la convention de rendu au domaine 7, D1126.)*

**2. Le dictionnaire, en tableaux** (D1215 — *ma forme, en
proposition*) : **une table par entité**, dans l'ordre des modules et
des entités de la configuration ; une ligne par champ :

| Champ | Type | Obligatoire | Défaut | Valeurs | Aide | Exemple |
|---|---|---|---|---|---|---|
| le libellé, avec les marques du diagramme — <u>souligné</u>, *italique*, \*, **gras** | le type en clair (« une date », « un texte de 40 caractères au plus » — la forme au rang 2, D1160) | oui / non (l'identité implique oui, D1170) | la valeur par défaut | les valeurs permises d'un énuméré, par leur libellé | le `hint:` ; la `description:` au détail | le `placeholder:` |

— **« peu de traduction »** : les libellés, les aides et les valeurs
viennent de la configuration par langue (D1101), le reste de la table
est le même dans toutes les langues ; les intitulés de colonnes sont
des items du catalogue du moteur (D1160).

**La zone d'analyse d'un champ, sur demande** (D1216 — « le
dictionnaire de données est une entrée vers une analyse claire de
l'information ») : sur la ligne d'un champ, une zone se déplie et
montre **les différentes valeurs possibles, les statistiques
d'utilisation, la volumétrie** — pour le décideur ou le contrôleur de
gestion, « savoir si une valeur a un sens ou est utilisée sans avoir
besoin de se connecter au modèle de données » ; pour le concepteur,
« les items utilisés ou pas », « les impacts d'une évolution ». *Mes
lectures* : à l'instance seulement (D1157 — vide au dépôt), dans la
limite de ce que le lecteur voit (D1155/D334) ; les valeurs distinctes
et leur compte, le taux de renseignement, les plages occupées (§8), le
nombre de lignes, les usages (D1168), les emplois et l'impact (D1198) ;
une édition peut l'inclure sur demande de l'émetteur, en instantané
daté ; les mesures viennent de la télémétrie et du stockage (D38).

**3. Qui le construit.** Syncytium, depuis **les informations que
fournit chaque item** : l'entité, le champ, le type, le hook livrent
leur ligne et leur figure par leur facette documentation (D1158) ;
**le contrat du hook de type gagne cette facette** — le type en clair,
ses contraintes, son exemple, dans chaque langue du moteur (D1162) —
à écrire au rang 2 dans [hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks) et [05-types.md](syncytium/02-modele/05-types.md).

**Où il se lit** *(ma lecture)* : l'annexe de la fonctionnelle (D1183)
en porte la version lisible, dans la langue du lecteur, bornée à ce
qu'il voit (D334) ; la documentation de l'information (le rang 2) la
version complète, par les noms, avec les formules et les emplois
(D1198). Chaque table renvoie à la section de son entité et la section
y renvoie (D1186) ; les termes du glossaire s'y lisent au survol
(D1184).

## 16. Les enchaînements *(le rang 1, étape 4 — acquis, D1185–D1186, D1194–D1196)*

La deuxième matière de la documentation fonctionnelle (D1121) : **ce
qui mène à quoi**.

- **La documentation suit le menu, comme un sous-plan des matières**
  (D1194) : le chapitre d'un module se structure par ses entrées de
  menu, dans leur ordre ; **chaque section est un écran, un rapport ou
  une action** ; les sous-menus des compositions (D439) font des
  sous-sections ; ce que le menu met en avant, la documentation le met
  en avant.
- **Le cycle de vie se décrit dans la section de l'entrée de menu**
  (D1195) : pour l'entité que l'entrée atteint, et ses enfants (les
  compositions de l'agrégat, D101), le diagramme d'états (§5) et la
  table des passages permis — **et chaque opération en graphe
  d'état, schématique** (D1436 : « des représentations schématiques via
  des graphes d'état afin de rendre la consultation très visuelle ») :
  ses étapes pour une suite, les états qu'elle fait franchir, ce qui la
  déclenche, calculé ; **les permis** — l'`allow` par état
  (D422), l'`allow` d'un champ (D886) — se lisent dans la section comme
  une propriété de l'entité ou du champ, avec les groupes qui les
  franchissent ; **une entité que le menu n'atteint pas n'est pas
  décrite dans la fonctionnelle** — elle reste au dictionnaire
  (l'annexe) et à la documentation de l'information.
- **Les opérations complètent la section** (D1196) : pour chacune, **les
  transformations qu'elle porte** (ses effets — `set`, `notify`,
  `document`, la promotion) et **ses conditions de déclenchement** — le
  bouton, le `when:` de l'automatisme (le cliquet — D354/D428), la
  période et son heure (D609/D943), les notifications et leurs
  destinataires (D108) ; **ce qu'elle fait vient de la description de
  son hook** (`description: ~{documentation.md}`, D645/D1122) ; **une
  opération qui en enchaîne plusieurs se décrit par la liste de ses
  étapes, chacune avec sa description** (D1227).
- **Les précisions du véhicule** (D1227) : l'entrée de sous-menu d'une
  composition (D193) fait sa section — la liste de l'enfant, tous
  possesseurs confondus, le possesseur en colonne ; la liste embarquée
  dans l'onglet reste à la section du possesseur ; l'accueil du module
  est une section, la première ; la table du cycle de vie porte, par
  état, les verbes permis et **le libellé des groupes que l'`allow`
  cite** ; les messages des règles se montrent **par des exemples — les
  gabarits résolus sur les `placeholder:` des champs** (D1229, qui
  amende D1227 : « La vente du 15/03/2026 précède l'achat du
  12/06/2015 ») ; **une notification sans destinataire
  remonte à tout le monde, dans la zone des notifications de
  l'application**, et par mail à qui le veut, par la configuration de
  son profil (D1228) — la section le dit ainsi, le socle (§6, chapitre
  2) décrit le réglage du profil.
- **L'ordre d'une section** (D1232 — « je ne vois pas la description
  des entités et de ses champs ») : **l'entité** — sa description, son
  visage, son identité ; **ses champs** — une table : le libellé, **le
  type en clair** (D1233 — « un texte de 40 caractères au plus »,
  « l'un de : … », « une date, calculée », « un budget (3.5) » — la
  référence par l'entité cible et sa section ; les formes à fixer au
  rang 2, D1160), l'obligation, l'aide, la description, les valeurs
  d'un énuméré, l'exemple du placeholder, le mode d'usage du composant
  (D1229) ; les calculés en italique ; **l'écran** — la liste, le
  formulaire et ses onglets, qui disposent ces champs ; puis le cycle
  de vie, les opérations, les règles ; une liste qui partage l'entité
  d'une autre renvoie à ses champs.
- **Les précisions de la banque** (D1229) : **une liste n'a de section
  que par son entrée de menu** ; une liste ou un graphique placés dans
  un écran se documentent dans la section de cet écran ; **chaque
  composant graphique porte un mode d'usage** — un texte générique du
  catalogue du moteur (D1160, ma lecture) — que la documentation de
  l'écran intègre à côté de la description du champ qu'il rend (le
  picker à création directe : « tapez un libellé absent pour le
  créer ») ; une liste ou un graphique qu'aucune entrée de menu ni
  aucun écran n'atteint n'est documenté nulle part — le concepteur
  déclare le menu (`menu:` du module, D351/D439).

**Jamais un chapitre à part pour
ce qui traverse les modules** (D1185) : le lien se raconte dans le
module qui le déclenche et dans celui qui le reçoit — **dans les deux
sens, par des annotations et des références** (D1186 ; mes lectures :
les liens calculés depuis la configuration — la référence vers l'entité
d'un autre module, l'association, la promotion et son déclencheur,
l'opération à `when:` sur les données d'un autre module, la
notification, le wizard qui change de module ; l'annotation générée
aux deux bouts, la référence = l'adresse de la page ; la même règle
entre les entités et les écrans d'un même module) ; ce qui se vit de
bout en bout est un scénario de persona (§22), appuyé sur le wizard.
**Les liens sont ceux que l'ingestion garantit** (D1198) : les
références et les associations entre entités et champs, dans les
traitements et les opérations ; la documentation les reprend pour
montrer les relations, **dire à quoi sert un champ** — propriété ou
calculé : les formules qui le lisent, les validations, les opérations
et leurs effets, les règles de reprise, les rapports, les écrans — et
**mesurer l'impact d'une modification du modèle** (le graphe complet
et l'analyse d'impact à la documentation de l'information, le rang 2 —
ma lecture).

## 17. Le guide d'exploitation *(le rang 7 — acquis, D1447–D1477 : installer et configurer, les treize fiches, la supervision quotidienne, le dépannage ; reçoit le chapitre 11 du premier §4 — D1242)*

**La neuvième documentation** (D1134) : « l'installation, la
configuration, la supervision et les opérations de maintenance » —
distincte du D.A.T., qui décrit les inter-connexions et le paramétrage
externe. La documentation de l'administrateur — l'écho de
[l'administration et l'exploitation](syncytium/10-administration/README.md) pour une instance : les
environnements et leur nature (production, staging, passif — D339), le
storage et les connecteurs de chacun, par leur `describe()` et leurs
paramètres **sans les valeurs confidentielles** (D944) ; le journal, ses
niveaux, sa rotation ; les règles de nettoyage (D1073) ; les opérations
périodiques et leur calendrier ; le registre des traitements (D698) ;
la reprise, ses passages et ses rapports (migration.md) ; les comptes, les groupes et les affectations ;
les commandes du moteur (`syncytium copy …`, `encrypt`, `rotate` —
D1080) ; les dépendances (D924). *À trancher* : ce qui vient de la
configuration seule et ce qui demande l'instance (les états, les
derniers passages). **Les variables d'environnement décrites** (D1442 :
« Dans le guide d'exploitation, une description pourrait être utile pour
compléter la documentation et guider l'équipe en charge de déployer
l'application de savoir ce qu'il faut faire ») — le D.A.T. les liste
(D1428), le guide les décrit une à une ; *ma lecture, au rang 7* : la
description vient de la classe du connecteur qui l'emploie, dans la
référence du core, et le texte de l'environnement ajoute le particulier
du site ; la nature, confidentielle ou non, et où obtenir la valeur.

### 1. Ce qui se génère et ce qui s'écrit (D1447)

**Trois matières** : la référence du core, ce que Syncytium écrit une
fois pour toutes ; le généré depuis la configuration de l'instance ; ce
qui demande l'instance, montré vide au dépôt (D1157). **Le généré** :
les environnements et leur nature (§28) ; par environnement, les
connecteurs sans secrets (D944), le journal et sa rotation (D343,
D1091), les règles de nettoyage et leurs rétentions (D1073), les
opérations périodiques et leur calendrier (D943) ; les commandes
instanciées avec les noms de l'instance — `syncytium copy production
staging` ; la description de chaque variable d'environnement (D1442),
venue de la classe du connecteur qui l'emploie. **Ce qui demande
l'instance** : la santé (D731), les derniers passages de la reprise et
leurs rapports, le registre des versions essayées (D326), les sandboxes
vivantes, la dernière sauvegarde, la dernière rotation, la dernière
lecture des avis de sécurité (D1445). **Ce qui s'écrit** : les
sauvegardes et leur politique si `backup:` ne le dit pas, qui fait
quoi, l'astreinte, les procédures du site — `pages: operations:` dans
le `documentation.yml` de l'environnement, *en proposition*. **Le
partage** : le guide explique comment ; le D.A.T. dit ce qui est
connecté, la maintenance (§23) analyse, le réglementaire (§18) porte le
registre ; le guide renvoie, il ne répète pas. **La complétude** (§20)
relève un environnement sans texte d'exploitation.

**Le chapitre « installer »** (D1447 : « Le chapitre "installer" est à
mettre dans la documentation et il est porté par l'instance.
L'installation doit pouvoir se faire par une seule ligne de commande la
même pour toutes les instances et toutes les versions de Syncytium.
Cette ligne de commande est décrite sur le site vitrine de Syncytium
que nous mettrons en oeuvre avec Syncytium ») — la ligne unique est `syncytium init` (D1360, confirmé D1450), qui lit
`from:` et récupère le core ; le chapitre la donne pour cette
instance, avec ses prérequis, puis ce que l'amorçage a produit — le
fichier des variables à renseigner (D1429) ; **le site vitrine est Syncytium
lui-même** (D1448 : « Syncytium lui-même seul est exploité par mes
soins. Il est le site vitrine de lui-même ») — une instance sans
projet, tenue par l'auteur, qui sert au public sa propre documentation
et le module de présentation de l'outil (le rang 9 pour le module, le
rang 10 pour Syncytium seul) ; **« Syncytium seul est une application
vide avec la documentation incluse »** (D1447).

### 2. Les procédures (D1449–D1450)

**Une fiche par procédure**, sur le même plan — quand et qui, le geste
ou la commande instancié avec les noms de l'instance, ce qui se passe,
ce qui est tracé (D62), ce qui peut mal tourner et la position de
sécurité (D745) — ; les fiches : la promotion d'une version (D340,
D344), la sandbox (D921–D922), la copie d'un environnement (D1080),
la sauvegarde et sa rétention (D727), la restauration d'une instance
(D728–D729), la restauration d'un enregistrement (D171), la rotation
des clés (D730), les secrets (D902), la relecture de la reprise (D1077,
D1079), l'arrêt et le redémarrage, le mode safe (D718), la mise à jour
du core (D17) ; **et la synchronisation entre instances** (D1449 : « La
synchronisation entre instance est à décrire et présenter ») — le lien
actif-passif et ses trois modes, `replication:` brut, différentiel,
synchrone (D724), la copie de la production vers le staging (D112–D113),
la bascule manuelle et son retour (D114), l'état du passif et son
retard à la santé (D731), la resynchronisation après une coupure ; **et la vérification d'une
sauvegarde** (D1450) — la restauration d'essai dans une sandbox depuis
une archive, la fiche qui prouve que les sauvegardes servent. Les
fiches sont la référence du core, instanciées ; le texte du site s'y
ajoute. **Une fiche dont la configuration manque** — pas de `backup:`,
pas de `replication:` — **dit que la procédure n'est pas disponible**
(D1476 : « précise que les procédures ne sont pas disponibles »), jamais
« sans objet », et nomme la clé qui la rendrait disponible. **Le
chapitre « installer »** (D1450) : la ligne unique est
`syncytium init` (D1360), avec ses prérequis, puis le fichier des
variables à renseigner (D1429).

### 3. La supervision quotidienne (D1451–D1454)

**Les CVE dans la supervision** (D1451 : « Le mail des faits marquants
doit inclure les CVE aussi quand cela est actif. Le nombre de CVE a
traité doit être présent sur le tableau de bord de la santé. ») — la
veille active (`security_advisories:`, D1444) : le tableau de bord de
la santé (D731) porte **le nombre de CVE à traiter** — les avis de
sécurité qui concernent le core ou les hooks et dont le core correctif
n'est pas installé —, le mail des faits marquants (D733) **les CVE
nouvelles de la période et le total restant** ; la veille inactive, le
tableau de bord et le mail disent qu'elle **n'est pas disponible**
(D1476). **La routine quotidienne porte deux éléments**
(D1452 : « Un tableau de bord - accueil de l'administrateur sur
l'application avec les principaux indicateurs. Puis, derrière chaque
indicateur le détail des points à valider. Un mail ou une notification
- qui rappelle les indicateurs et faits présents dans le tableau de
bord. Le document décrit ce tableau de bord et les éléments qui
représentent et présente la priorité des éléments à observer et
vérifier quotidiennement ») — **le tableau de bord**, la santé (D731),
accueil de l'administrateur, ses indicateurs et derrière chacun le
détail à valider ; **le mail ou la notification**, le rappel des mêmes
indicateurs et faits (D733, D748) ; **la priorité** (D1453 : « La
priorité 1 qui manque est la disponibilité du projet et sa charge (CPU
et disque) / congestion ») — **1. la disponibilité et la charge** :
l'application répond, le processeur, le disque, la congestion — les
files d'attente (D686), les 429, les tâches en attente —, rapportés au
dimensionnement de référence (D1430) pour dire la marge ; puis la santé
des connecteurs et du passif, les passages de la nuit, les erreurs et
les avertissements, les CVE à traiter, les sauvegardes, les tickets
ouverts — le guide décrit chaque indicateur, son détail, ce qui est
normal, et cette priorité (D1454). **Les alertes de l'instance**,
calculées (D1454) : ce qui alerte et à quel seuil — la charge au-dessus
de la marge, le connecteur muet et sa page de maintenance (D626,
D627), le retard du passif, la version dépréciée encore appelée (D742),
l'avis de sécurité nouveau (D1451), le ticket sans mise à jour
(D1366) —, par quel canal, vers qui. **Le journal** : où il est, par
environnement, son niveau, sa rotation, sa rétention au nettoyage
(D343, D1073, D1091) ; comment le lire — les niveaux, les événements
de sécurité, l'agrégation (D926) ; qui le lit — le concepteur, et
l'administrateur par le puits de logs. **Les passages de la reprise** :
les cinq états et les rapports (D1077, D1079, D1302), le sens d'un
rejet, ce qu'on fait quand un passage échoue, la relance et le renvoi à
la fiche de la relecture. **Ce qui s'écrit** : qui surveille ici et
quand, l'astreinte, dans le texte du site. **Les ouvertures vers
l'extérieur** (D1454 : « La supervision externe à décrire aussi dans le
DAT comme étant une ouverture vers l'extérieur. Il y a aussi la
connection des journaux vers un outil externe (comme par exemple
Sentry). Dans le guide d'exploitation décrit comment y accéder et les
règlages à faire pour vérifier le bon fonctionnement de l'application
et la connexion des journaux. ») — au D.A.T. (§28), deux nœuds de plus
sur le schéma quand l'environnement les déclare, l'outil de supervision
qui interroge l'API de la santé (D731) et le puits des journaux ; au
guide, deux fiches : **brancher la supervision externe** — l'adresse de
l'API de la santé, son format, son authentification par compte
technique, le réglage de l'outil, l'essai — et **connecter les
journaux** — le puits déclaré au `logging.yml`, les niveaux envoyés, le
réglage de l'outil, l'essai.

### 4. Le dépannage (D1455–D1464)

**Le catalogue des erreurs du core**, calculé : chaque erreur que le
moteur peut émettre à l'exploitation, par son code et son texte — **dans la
langue technique de l'instance** (D1460, qui amende D1455 : « Le
catalogue doit pouvoir se décliner dans les différentes langues
supportées par Syncytium. Par contre, la langue est définie à la
configuration et n'est pas modifiable ») — choisie à
l'installation parmi les langues du core **ou une langue apportée par
le projet** (D1465), écrite à l'environnement par `syncytium init`,
`language:` de `syncytium.yml`, immuable (D1473, D1531) —, la cause probable et le remède, le renvoi à la fiche de procédure ; la référence de Syncytium
(D1411), instanciée ; les erreurs des utilisateurs, la validation, les
droits, sont à la fonctionnelle et au contrat d'API. **Les familles**,
dans l'ordre où on les rencontre : l'application ne démarre pas, le
diagnostic de non-démarrage (D745, D902, D919, D330) ; un connecteur ne
répond plus (D626–D627) ; la reprise échoue ou s'interrompt (D1077,
D1079) ; une version refusée à l'ingestion (D326, D928) ; la charge,
les 429, les files qui débordent (D105, D686) ; la synchronisation en
retard (D724) ; l'authentification en panne et le mode safe (D718).
**Ce qui demande l'instance** : les erreurs des derniers jours, lues au
journal, le remède en face ; vide au dépôt (D1157). **L'arbre de
décision, schématique** (D1456 : « y inclure une représentation
schématique pour une lisibilité. Le guide d'exploitation est dédié à
une équipe technique le concepteur ou une société tierce. La TPE mettra
rarement les mains dans ce document ») — où regarder d'abord, la santé,
le journal, la fiche ; à qui s'adresser, l'administrateur, le
concepteur pour la configuration, l'intégrateur pour le réseau, la base,
le fournisseur d'identité (D1426) ; en Mermaid, la forme au domaine 7.
**Ce qui s'écrit** : les contacts à appeler ici, dans le texte du site,
« cela viendra compléter éventuellement la configuration du crédit de
l'application » (D1457 — `author:`, `contact:`, D1153/D1355) ; **les
erreurs d'un hook, codifiées** dans sa section `errors:` (D1461, qui
amende le md dédié de D1458) — par code : le message à gabarit du
journal, la description facultative, l'arbre de résolution que le guide
schématise et qu'une IA peut exploiter pour trouver et corriger ;
chaque élément par langue (D1460) ; **le gabarit porte sur le
message, la description et l'arbre**, pour personnaliser la résolution
de l'incident identifié, et **l'arbre est fait de nœuds — une analyse,
des branches pour les cas — acyclique par construction** (D1462) ;
**les erreurs se transcrivent dans le guide** : sur la console, l'erreur
lue au journal s'ouvre sur son arbre résolu avec ses valeurs ; dans
l'édition, toutes les erreurs possibles ; une équipe tierce reçoit des
éléments clairs ; **le raccourci selon le niveau** (D1463 : « Une trace
en debug n'est pas une erreur et ne nécessite pas d'arbre de résolution.
Par contre, une erreur nécessite un maximum de détail ») — le code et le
message pour `verbose`, `debug`, `info` ; la description dès `warning` ;
le détail entier, l'arbre compris, pour `error` et `exception` ; la
complétude relève une erreur sans arbre, jamais une trace ; **pour une
erreur, acquis** (D1464) : le
niveau du journal, la famille du dépannage, la position de sécurité,
le rejouable, qui résout et par quel canal, les paramètres typés du
gabarit, le renvoi à la fiche ; les erreurs du core codifiées de même
(D1403), le catalogue fond les deux — acquis (D1464). **Le mode safe, le dernier
recours** (D1459 : « Le mode safe utilise un mot de passe fixé à
l'installation … Ce mot de passe est présent dans le guide
d'exploitation en clair. Dès que l'authentification est configurée et
validée et qu'il y a la présence d'un administrateur, ce mot de passe ne
sera plus accessible quoiqu'il en soit. Le mode safe est le dernier
recours quand toutes les autres actions auront échoué ») — le guide le
montre tant que l'authentification n'est pas validée ; ensuite il dit
que le mode safe existe, comment le lancer, et que le mot de passe
n'est plus accessible.

*La déclinaison sur l'entrepôt est validée (D1476) ; la colonne 9 de
la matrice est écrite dans les onze artefacts et la matrice d'ensemble,
validée ; le rang 7 est clos (D1477).*

## 18. La conformité *(le rang 3 — acquis, D1317–D1346)*

« Le document que la TPE peine à tenir, Syncytium le génère » (D698) :
**le registre des traitements**. **Le traitement** (D1317) : « une
opération ou une suite d'opérations impliquant au moins un champ avec
l'option rgpd. L'entité portant le champ rgpd: décrit le stockage de
cette donnée. Le module portant au moins une entité avec un champ rgpd:
est soumis à la RGPD. L'anonymisation et le nettoyage sont des
traitements qui viennent appuyer le réglementaire en tenant la
fréquence des opérations, de la règle portée par l'opération, ... » —
*mes lectures* : les lignes du registre sont des opérations — les
quatre actes du socle sur une entité marquée, les opérations déclarées
dont le contrat lit ou écrit un champ marqué, les règles de reprise qui
l'écrivent, l'import et l'export, les notifications et les mails qui
l'emportent, les webhooks, l'appel du LLM (D957), et les traitements
d'appui — `anonymize` (D697), le nettoyage (`cleanup.yml`, D1073), la
rétention échue (D698) — avec leur fréquence (D943) et leur règle ;
l'entité donne le stockage (le dictionnaire, chapitre 3),
l'historisation, la confidentialité ; le module est le périmètre
soumis, une section du registre par module. **Une suite d'opérations a
trois formes** (D1318) — le wizard, l'action qui en définit une
(`operations: [ … ]`, D609), le déclencheur qui référence une opération
ou une liste (`when:`, `every:`) — : *ma lecture*, une suite est **un seul
traitement** (D1329) — son responsable, sa base légale, sa finalité
écrits une fois, ses étapes dans l'ordre avec ce que chacune lit ou
écrit ; une opération du socle lancée par trois suites apparaît trois
fois ; un champ marqué touché par une étape marque la suite entière. Les champs marqués
`rgpd:` (D695), le marquage généralisé par le type (D1178). **Un projet
sans aucun champ `rgpd:` n'est pas forcément une anomalie : Syncytium
ne décide pas de ce qui est réglementaire** (D1319 — amende D1177) : le
registre écrit « aucun traitement », la complétude ne relève pas
l'absence de marquage. **Le responsable du traitement** (D1320) : « une
propriété d'un traitement … un groupe d'utilisateurs, rendant sa
définition et sa vérification plus simple » ; un traitement sans
responsable « peut apparaître comme non précisé dans la documentation,
le concepteur pourra compléter » — *ma lecture* : la clé `controller:`
sur l'opération, le wizard, le déclencheur, héritable du module et de
l'entité par la cascade (D359) ; qui peut déclencher reste l'`allow:` et
le degré ; **la forme** (D1321) : « la réglementation présente la
documentation des traitements groupée par module. La référence aux
données exploitées par les traitements viennent compléter la section du
traitement » — *ma lecture* : une section par module soumis, une
sous-section par traitement — **avec son graphe d'état, schématique**
(D1436) : la donnée d'origine, les étapes, les destinataires, la
rétention et l'anonymisation au bout — (son nom, sa forme, son responsable, qui
peut le déclencher, sa fréquence, sa règle), puis les données qu'il
exploite — les champs `rgpd:` par entité, leur niveau, leur stockage
(le renvoi au dictionnaire), leur rétention, les connecteurs sortants. **Le bloc `rgpd:` du
traitement** (D1322) : « la clé "rgpd:" qui déclinera les propriétés
propres à la RGPD comme "controller", "legacy", "purpose" ... » — la même
clé qu'au champ, où elle marque (D695) ; au traitement, le bloc :

```yaml
operations:
  relance_impayes:                 # une opération déclarée — un traitement
    operations: [ select_impayes, notify ]
    rgpd:
      controller: comptabilite     # le responsable — un groupe (D1320)
      legal: contract              # la base légale, à valeurs fermées (D1326)
      purpose: Relancer les clients en retard de paiement   # la finalité, par langue
```

**Le même bloc dans les settings, global au projet** (D1323 : « rgpd:
se décline pour une visibilité globale dans tout le projet ») —
`settings: { rgpd: { controller: direction, legal: contract } }`,
les défauts de tout traitement ; **quatre niveaux** (D1324–D1325 :
« rgpd: apparaît dans les settings du projet, du module, de l'entité ou
d'un traitement ») — le module et l'entité les surchargent dans leurs
settings, le traitement dans son bloc, propriété par propriété, le
plus proche l'emporte ; à l'entité, le bloc des settings se distingue
du marquage de ses champs par sa place ; les actes du socle sur une
entité marquée prennent le bloc de l'entité, à défaut du module *(ma
lecture)* ;
**`legal:`** (D1326) : les six valeurs du RGPD — `consent`, `contract`,
`legal_obligation`, `vital_interests`, `public_task`,
`legitimate_interest` — et, pour chacune, un paragraphe en clair porté
par le catalogue du moteur, par langue (D1160) : le concepteur écrit la
valeur, Syncytium le texte. **Une propriété absente à tous les
niveaux** est « non précisée » au registre et la complétude la compte ;
un groupe inconnu en `controller:` est une erreur d'ingestion ;
`purpose:` est un texte par langue (D1327). **La rétention et
l'échéance** (D1328) : « la rétention est déjà portée par l'opération
de cleanup. La rétention est la plus longue période parmi les
traitements. L'échéance de la validité de la donnée portée par
l'anonymisation » — **le nettoyage reste aux fichiers et aux traces, l'anonymisation
des enregistrements porte sa règle et sa fréquence** (D1334 :
`rgpd.anonymize` déclarée avec `every:` et son `filter:`), le registre
fait la somme — par donnée marquée, la rétention résultante et
l'échéance, à l'instance (D1329) ; **le pays du
stockage**, `countries:` dans la section `rgpd:` du connecteur, une
liste (D1345) — le lieu
du storage, les transferts hors Union des connecteurs sortants. **Les droits des
personnes** (D1330) : un chapitre par module soumis — pour chaque droit,
l'opération qui le sert, qui l'exécute, ce qu'elle produit ; le texte de
chaque droit et le délai légal au catalogue du moteur ; **le projet
déclare le contact du responsable et le DPO** — `settings: { rgpd: {
controller: direction, contact: …, dpo: { name: …, email: …, phone: … }
} }` *(ma lecture de la forme)* ; la limitation est servie par l'`allow:`
par état que le concepteur déclare (D1172), l'effacement par
`anonymize` (D697), l'accès et la portabilité par **l'extraction — `rgpd.extract(identity)`, la
vingtième opération du socle, au plancher `manager`** (D1331, D1333 — la
famille `rgpd` des opérations réglementaires, `rgpd.anonymize` y entre) ; **le
marquage de l'identité civile** (D1332) : « rgpd sur un champ pour
marquer l'identité d'une personne (Nom, Prénom, ou autre propriété) -
ici, l'identité n'est pas un identifiant unique mais l'identifiant
civil de la personne. En apportant cette précision et en parcourant
l'arbre de la donnée, nous pouvons définir toutes les données liées à
une personne et que ces données lui sont personnelles » — *ma lecture* :
`rgpd: identity`, une quatrième valeur ; `rgpd.extract` cherche sur ces
seuls champs, exacte ou normalisée, présente les enregistrements trouvés, le
responsable confirme, puis Syncytium suit les références et les
compositions (D1198) et réunit ce qui est lié ; le résultat, une édition
à cartouche (D1142), journalisée (D62) ; l'opposition et le retrait du
consentement par l'anonymisation des seuls champs `consent`. **Les
mentions d'information** (D1335) : générées depuis le registre — le
texte du socle `rgpd.notice`, par entité marquée ou par module, dans
chaque langue, assemblé des blocs `rgpd:` et des paragraphes du
catalogue — ; **« le concepteur ancre l'opération à son choix »**, par
un `paragraph` (D488), sur le formulaire, la page d'accueil, l'édition
de `rgpd.extract` ou ailleurs ; **« si l'option n'apparaît pas et que
"rgpd" est présent, un manque doit être notifié »** — la complétude
compte la mention non ancrée ; la provenance (D178) entre dans la
mention en mots simples et dans la documentation pour le contexte.
**La journalisation des accès** (D1336) : par module soumis, un chapitre
des mentions — le texte généré dans chaque langue et ses places — et
un chapitre de la journalisation — ce qui est audité (le `sensitive`
d'office, `trace: audit`, D702–D704), ce qui est journalisé (les actes,
les refus, D43), qui consulte (`administrator`), la rétention et
l'anonymisation de l'audit (D41), les comptes à l'instance. **La sécurité de l'instance** (D1337 — la
cinquième élargie à la sécurité) : un chapitre au niveau du projet —
**les dépendances** du moteur et des hooks avec leurs versions,
calculées à l'instance, les failles « identifiées hors du moteur »
(D924) ; **le code tiers** — les hooks d'interface câblés, les origines
autorisées de l'environnement (D918), les connecteurs en `unencrypted:`
signalés (D705) ; **les secrets** — par connecteur, les clés `*` par
leur nom, jamais leur valeur (D944), le chiffrement au repos et en
transit (D707, D902) ; **les mesures de sécurité du registre renvoient
à ce chapitre** ; **Syncytium ne qualifie pas la sécurité** — des
faits, ni verdict ni note (D1319) ; **la structure** (D1338) : une
section par principe — les lignes de la carte du chapitre 7, « les
douze » de [security.md](syncytium/07-securite/README.md) à l'époque (D1819) —,
chacune en trois paragraphes, le socle, la configuration, l'instance ;
en tête, un sommaire des douze avec un mot d'état — déclaré, vérifié,
absent. **L'accessibilité** (D1339–D1341) : « Syncytium va s'appuyer sur
RGAA. Mais, Syncytium ne pourra pas répondre aux 106 points portés par
cette norme. Cependant, en utilisant les tests, nous pouvons préciser
les cas qui passent et ceux qui ne passent pas. Et, nous nous
limiterons à cela. Le but, ici, est de montrer à quel niveau nous
sommes pas forcément un objectif à atteindre » ; les critères **testés
par Syncytium et enregistrés dès l'ingestion**, pour les composants
endogènes comme exogènes — le chapitre montre, par critère, passe, ne
passe pas, non testé, et par composant le détail *(ma lecture)* ; **la
déclaration d'accessibilité**, un texte du concepteur dans
`accessibility:` de `documentation.yml` du projet, le texte seul.
**Les obligations du secteur** (D1342) : `regulation:` de
`documentation.yml` d'une entité ou d'un module — le chapitre les
reproduit par module et y joint ce que le registre sait, les rétentions
et les bases légales *(ma lecture)* ; **les droits des
personnes** — l'usager demande **l'extraction des traitements et des
informations qui le concernent** ; un responsable métier ou un
administrateur exécute la requête, qui produit une édition à cartouche
(D1142, D1149) ; **la matrice des droits** — les groupes, leur
composition (D1099), leur degré (D699), ce que chacun lit et écrit ; **la sécurité de l'instance** — les
dépendances du moteur et leurs versions (D924), le code tiers servi au
navigateur (D918), le chiffrement des secrets (D902/D944). Pour
l'administrateur, le DPO et l'usager — ce dernier sous l'angle de ses
seules données.

## 19. Le parcours guidé *(fondu dans §22 — D1187)*

D258 fait de la `description:` « la matière du tutoriel » : la
documentation **génère un tutoriel**, module par module, écran par
écran dans l'ordre du menu — à quoi sert l'écran (sa description), les
champs qui comptent (leurs `hint:`), les opérations offertes, l'écran
suivant. Il se lit à part, dans la documentation fonctionnelle, et
pourrait **se jouer dans l'application** : la première consultation
(D209) étendue à un tour guidé, pas à pas. **Tranché (D1187)** : le
parcours guidé est **fondu dans les scénarios des personas** (§22) — le
tour des écrans d'un persona est le squelette généré de ses scénarios ;
il n'est plus un chapitre de la documentation fonctionnelle, mais
**reste disponible à la demande de l'utilisateur** — le tour de tous
les écrans que ses droits lui ouvrent, qui peut apporter plus
d'éléments que le scénario d'un persona ; joué dans l'application (ma
lecture : le texte seul n'a plus d'objet, le scénario le porte).

## 20. La complétude de la documentation *(le rang 1 — acquis, D1173/D1177/D1182/D1199/D1221)* *(le rang 8, étape 1 — acquis, D1478–D1488 : l'inventaire, le rapport, l'ingestion, la mesure des cinq cas)*

Le rapport du concepteur, à la façon de la couverture (D861/D1060) :
**ce qui n'est pas décrit** — les entités sans `description:`, les
champs sans `hint:` ni `description:`, les énumérés sans libellé, les
opérations et les hooks sans description ni md, ~~les surfaces sans
`description:`~~ (retirées, D1484 : le masque par défaut se construit
de l'entité), **le traitement sans responsable**
(D1320 — « non précisé ») et **la mention d'information non ancrée**
quand `rgpd:` est présent (D1335) ; non l'entité sans marquage `rgpd:` — un
projet sans champ marqué n'est pas une anomalie, Syncytium ne décide
pas de ce qui est réglementaire (D1319, amende D1177) —, **les champs libres d'un
formulaire d'appel** sans `hint:` ni `description:` (D1230) ; un taux par module et par version ;
dans la documentation technique, et à l'ingestion comme avertissement.
**Un défaut du socle n'est pas un manque** (D1173) : `history:` tu, les
droits tus — la documentation dit en clair ce qui s'applique, la
complétude ne relève que ce qui devrait être écrit et ne l'est pas —
**sauf quand le défaut tient lieu d'un texte destiné au lecteur** : le
`label:` absent est le gabarit `${name}` du socle (D1181), il s'affiche
tel quel, et la complétude le compte (D1182) ; le champ sans `hint:` ni
`description:` n'est pas au masque — « son nom suffit » (D1191) — mais
reste dans le rapport (D1199).

**L'inventaire consolidé** (D1478 — le rang 8, l'étape 1) : ce que les
rangs 1 à 7 ont posé, rassemblé ; chaque manque nomme la clé à écrire
et la documentation qu'il affaiblit.

| Le manque | La clé à écrire | La documentation affaiblie | Où c'est dit |
|---|---|---|---|
| **Le modèle** | | | |
| le module sans description | `description:` du module | la fonctionnelle | D1485 |
| l'entité sans description | `description:` de l'entité | la fonctionnelle, le dictionnaire | §20, D1177 |
| le champ sans aide ni description | `hint:` ou `description:` du champ | la fonctionnelle, le dictionnaire | D1191, D1199 |
| le libellé absent — le nom nu `${name}` s'affiche | `label:` du champ ; `title:` de l'entité, son nom d'usage (D1120) | toutes — un texte pour le lecteur manque | D1181–D1182, D1485 |
| l'énuméré sans libellé | le `label:` de la valeur | la fonctionnelle, le dictionnaire | §20 (le rang 1) |
| le type personnalisé sans description | `description:` du type | le dictionnaire (§15), l'information | §15 (le rang 2) |
| le md manquant d'un type ou d'un composant ajouté | `description:` de la fiche, un md par langue | le développeur | D1403, §27 |
| **Les surfaces et les traitements** | | | |
| l'opération ou le hook sans description ni md — la finalité RGPD de l'opération, `rgpd.purpose:`, compte comme sa description (D1487) | `description:` ; le md du hook ; `purpose:` | la fonctionnelle, le développeur | D1196, D1227, D1403, D1487 |
| l'entrée de webhook sans description | `description:` de l'entrée | le contrat d'API (§10) | §27, étape 4 |
| l'erreur codifiée sans arbre de résolution — jamais une trace | `resolution:` dans `errors:` | le guide d'exploitation (§17) | D1463–D1464 |
| le groupe sans persona — un persona généré, nommé par le groupe | `persona:` du groupe | la fonctionnelle (§22) | §22, D1182 |
| **Le réglementaire** | | | |
| le traitement sans responsable — « non précisé » au registre | `controller:` | la réglementation (§18) | D1320 |
| la propriété du traitement absente à tous les niveaux | `purpose:`, la rétention… | la réglementation | D1320–D1327 |
| la mention d'information non ancrée quand `rgpd:` est présent | le `paragraph` de la mention | la réglementation, la fonctionnelle | D1335 |
| **Le projet et l'instance** | | | |
| le projet sans texte de support | `pages: support:` | le projet et le support (§26) | D1377 |
| l'environnement sans description | `description:` de l'environnement | le D.A.T. (§28) | D1426, §28 |
| l'environnement sans texte d'exploitation | `pages: operations:` | le guide d'exploitation (§17) | §17, chapitre 3 |
| la variable référencée sans valeur — à l'instance seulement | la valeur dans le fichier des variables | le D.A.T., le guide | §28, chapitre 3 |

**Ce qu'elle ne compte pas**, dit en clair (D1478) : un défaut du
socle — `history:` tu, les droits tus (D1173) ; **la surface sans
`description:`** — « Les surfaces sans masque ne sont pas une anomalie.
La définition d'une entité doit permettre de construire un masque par
défaut sans avoir besoin d'en définir un » (D1484), la description de
la surface est une surcharge pour un usage particulier ; l'entité sans aucun
`rgpd:` (D1319) ; le `placeholder:` absent, la cellule d'exemple reste
vide (§14) ; une langue de la version manquante — une erreur
d'ingestion, non un manque (D1474) ; la référence du core et la skill
(§27) ; les postes informatiques et les navigateurs du D.A.T. (§28) ; un texte écrit
par une IA — pour Syncytium, un texte du concepteur, passé par le dépôt
et sa relecture (D1226, qui clôt D1169). Les questions sans réponse de
l'assistance ne sont pas un manque de description : elles vont à la
supervision (§23).

**Le seuil** (D1221) : **une ligne de commande mesure la complétude,
avec le même moteur que celle qui génère la documentation** ; **le
seuil est à la discrétion du concepteur** — « s'il souhaite diffuser
une version sans documentation, c'est son choix » ; Syncytium mesure et
rapporte, jamais ne refuse. *Ma forme* : `syncytium document
<environnement> <documentation> --check [--version] [--language]` — le
même verbe et les mêmes options que la génération (§21), `--check`
mesure sans produire : le taux par module et par version, la liste de
ce qui manque, un code de retour qui porte le taux pour le script d'un
concepteur qui voudrait son propre seuil ; le rapport de `notify:`
(D1167) est ce même résultat.

**La forme du rapport** (D1479 — le rang 8, l'étape 1) : **trois axes —
la version, le module, la documentation** ; chaque manque de
l'inventaire appartient à une documentation (la colonne « la
documentation affaiblie » ci-dessus), un manque qui en affaiblit deux
compte dans chacune ; **un taux par module et par documentation, sans
pondération** — les éléments décrits sur les éléments attendus — ; **la
liste des manques, une seule table par nature du manque — sa première
ligne la nature, la deuxième les deux colonnes, le fichier et la clé
d'accès complète, puis le détail** (D1485–D1486 :
`technique.article.fields.code.hint`). Le rapport se lit du
général au particulier : la version, chaque documentation et son taux,
chaque module ; `--check` et `notify:` produisent le même rapport.

**À l'ingestion** (D1480–D1481 — le rang 8, l'étape 1) : l'ingestion
d'une version, beta ou production, calcule le rapport avec le même
moteur que `--check` — **un seul calcul pour tous les usages** (D1481 :
« Le même calcul pour les différents usages colle avec la philosophie du
projet. On évite de dédupliquer les contrôles »), **un seul rapport**, produit
au dépôt par la commande, à l'ingestion, et par `notify: beta →
completeness` (D1167) — et **le garde avec la version** au registre des
versions essayées (D326) : la documentation technique montre la
complétude de chaque version active sans recalcul. **Au journal, une
seule ligne `info`** par ingestion — la version et son taux —, jamais
un `warning` : **« l'administrateur n'a pas besoin de l'utilité de la
complétude. Seul le concepteur s'en sert pour garantir que sa version
fournisse une qualité de service suffisante et que la version sera
pleinement exploitable »** (D1480) — rien à la santé (D1452), rien aux
faits marquants ; la liste des manques ne va qu'où le concepteur lit :
la commande, la notification aux groupes qu'il choisit, la
documentation technique. Jamais un refus (D1221). **Si une erreur se
glisse à l'ingestion** (D1482) : un message d'erreur au journal, au
niveau `error`, **avec les manques bloquants** — ceux de configuration.md
§5, la liste canonique : une langue manquante, un texte sans une langue
de la version (D1474–D1475), un hook sans sa langue (D1163), un
catalogue incomplet (D1468), un plan de promotionnelle qui cite une vue
non marquée (D1500)… — ; **cela n'enlève rien à
la mise à disposition du rapport** de complétude ; dans les autres cas,
**le rapport d'ingestion est disponible pour chaque version** — deux
rapports, l'ingestion qui dit si la version est servie, la complétude
qui ne bloque jamais, tous deux au registre des versions essayées.

**Les orphelins dans le rapport** (D1483 : « ajoute l'analyse des
orphelins dans le rapport de complétude (ça peut être lié à un oubli
d'un fichier) ») : après la liste des manques, **les fichiers du projet
qu'aucune clé ne cite** (D956 — toute référence s'écrit `~{…}`) — un
texte écrit, jamais référencé, peut-être un oubli ; hors du taux, ce
n'est pas un élément non décrit. **La mesure au dépôt** (la lecture 4) :
`tools/completeness.py`, à l'image du traceur d'orphelins (D1240), lit
la configuration d'un exemple et produit ce rapport — l'inventaire, le
taux par documentation et par module, la liste des manques avec la clé
et le fichier, **les défauts d'ingestion visibles au dépôt** (D1502 —
hors du taux : un texte sans une langue de la version, un hook sans sa
langue, un plan de promotionnelle citant une vue non marquée), les
orphelins ; les cinq cas mesurés le 25/10/2026.

## 21. La diffusion *(le rang 0, étape 6 — acquis, D1167–D1168)*

Comment la documentation parvient à ses lecteurs — **sept canaux**,
chacun déclaré ou implicite, mis en regard des lecteurs de §3 :

| Le canal | Ce qui passe | Le format | Pour qui | Déclaré où |
|---|---|---|---|---|
| **1. dans l'application** | les masques (§7), la page de chaque module et de chaque surface (le « ? »), l'assistance (§25), le parcours guidé (§19), la planche d'un wizard (§24), la documentation servie à ses niveaux (D1138) | la page servie par l'application — l'édition *lisible* (§11) | qui a un compte, à ses droits et dans sa langue (D1139–D1147) | implicite — toujours |
| **2. en fichiers, au dépôt** | toutes les documentations, générées depuis la configuration seule, sans les chapitres de l'instance (D1157) ; versionnables avec le dépôt du client (D336) — **un produit, non une maison : la documentation, dans son ensemble, est portée par l'application (D1348, confirmée D1351)** | Markdown, HTML — *lisible* ; la forme au domaine 7 (D1126) | le concepteur | `output:` de l'environnement (§12) ; la commande `syncytium document` (D1167) |
| **3. l'édition** | un extrait figé, à cartouche (D1142), au gabarit (D1143), au filigrane s'il est beta (D1145), dans la langue et la version de l'émetteur (D1144) | PDF ou HTML — *imprimable* ou *lisible* | qui n'a pas de compte — l'usager (D1149), l'auditeur de passage, l'hébergeur ; préparée par un `manager` ou un `administrator` qui décide de la diffuser | `templates:` de la version (§12) |
| **4. notifié** | ce qui se rapporte : les notes d'une version promue et ce qui change, le rapport de complétude (§20) — le mécanisme des notifications (D108/D397), de nouveaux déclencheurs ; les usages, eux, s'intègrent à la documentation de chaque composant (D1168) | la notification, le corps du mail, une pièce jointe PDF | les groupes destinataires | `notify:` (§12, D1167) |
| **5. imprimée** | un chapitre ou le tout (D53/D187) ; les planches des modes opératoires, une page A4 chacune (§24, D1129) | PDF — *imprimable* ; la dimension de page du gabarit | l'opérateur, le papier sur le bureau | les gabarits (§12) |
| **6. publiée** | l'édition de l'API, servie aux techniciens (§10) ; **le mode public** — la page de présentation, sans aucun droit (D1150) | HTML — *lisible* | le technicien ; le prospect | `publish:` (§12) ; `visibility:` au projet (D1151) |
| **7. l'édition machine** | le méta-schéma et ses descriptions, aux droits du compte (le rang 2) | JSON ou YAML — *machine* | l'analyste, l'assistant | implicite — par l'API |

**Les défauts** (D1167 — acquis) : les canaux 1 et 7 sont le socle,
jamais désactivés ; les canaux 2 à 6 se paramètrent (§12) et valent par
défaut ainsi — le dépôt sur demande, l'édition sur demande, la
notification à la promotion d'une version, l'impression à la demande,
la publication selon `visibility:`.

**La commande du dépôt** (D1167–D1168 — acquis) :
`syncytium document <environnement> <documentation> [--version x.y.z.w]
[--language fr]` — **la documentation à générer est l'une des neuf**,
par sa clé anglaise (D335) : `functional`, `information`, `developer`,
`architecture` (le D.A.T.), `regulation`, `promotional`,
`maintenance`, `project`, `operations` (le guide d'exploitation) — ou
`all` ; sans version, la plus élevée des actives (D1123) ; sans langue,
celle du poste informatique (D1114) ; le résultat dans `output.directory`, au format
de `output.formats` ; **`--check` mesure la complétude sans produire**
(D1221 — le même moteur ; ma forme).

**La commande des langues** (D1465) : `syncytium language fr pt` —
`fr` la langue de référence, `pt` la langue souhaitée — construit le
hook de langue (D1467) d'une langue que le core ne porte pas — sa
fiche et son catalogue à traduire, tous les items du core avec leurs
textes de référence, et eux seuls (D1466) ; le concepteur le traduit
item par item ; sur un hook existant, les compléments et l'avis des
clés obsolètes (D1470) (hooks.md, configuration.md §3.4).

## 22. Les scénarios d'utilisation par des personas (D1127) *(le rang 1, étape 5 — acquis, D1200–D1210)*

**Le plan de test est écarté** — les tests relèvent du développement
(D869) — **et remplacé par des scénarios d'utilisation de l'application
par des personas** (D1127). **Le parcours guidé (§19) y est fondu**
(D1187) : le tour des écrans d'un persona — ses seuls écrans, dans
l'ordre du menu — est le squelette généré de ses scénarios ; le tour
complet reste disponible à la demande de l'utilisateur. **Les modes
opératoires (§24) y sont fondus aussi** (D1188) : la planche est la
forme condensée d'un scénario — une à trois planches, synthétiques, un
enchaînement d'écrans et d'actions. *Mes
propositions* : **un persona par groupe
d'utilisateurs** (D414 — le commercial, le logisticien, le bureau
d'études, la direction du cas 5) : une personne fictive nommée, son
rôle, ce qu'elle vient faire ; ses droits sont ceux du groupe, qui
filtrent ce qu'elle voit (D193/D334). **Un scénario** = un parcours
dans l'application, dans la langue de l'utilisateur : le persona, son
but, la fréquence, le point de départ (l'entrée de menu), les étapes
(les écrans traversés, les champs saisis, les opérations déclenchées,
les états franchis — §16), le résultat. **Ce que Syncytium génère** :
pour chaque groupe, les squelettes des scénarios que ses droits
permettent — créer, consulter, modifier, supprimer chaque entité
accessible, déclencher chaque opération, mener chaque cycle d'états ;
**ce que le concepteur complète** : le nom et le rôle des personas, les
scénarios métier (les fichiers complémentaires — D1122). *Où se
déclarent les personas, la part générée et la part écrite : la
proposition de l'étape 5, plus bas.*

**Le persona s'appuie sur les wizards** (D1130 — « ce que nous avons
déjà décrit dans la constitution des GUI, les wizards »). Le wizard
([le wizard](syncytium/04-composants/06-surfaces.md) — D546–D552, D594) est déjà **un
scénario fait surface** : une démarche guidée en `steps`, chaque step
un écran, certains portant une opération pré-exécutée, le fil d'Ariane
qui dit le chemin parcouru (D505), la transaction tenue ouverte jusqu'à
la validation finale (D594), le menu qui l'adresse (`[@wizard]` —
D439). L'auteur le confirme : **« les wizards décrivent la succession
de tâches pour réaliser une opération… ça se marie bien avec mon
concept de persona et de fonctionnalités de bout en bout »** — le
scénario d'un persona est **une fonctionnalité de bout en bout**, et le
wizard en est la succession de tâches dans l'application. *Mes
lectures* : **chaque wizard qu'un persona peut atteindre est l'un de ses
scénarios**, déjà écrit par le concepteur dans la configuration — ses
steps en sont les étapes, le `title:` du wizard le but, ses opérations
les actes ; les scénarios générés par les droits (créer, modifier,
supprimer, mener un cycle) complètent ceux que les wizards portent ; et
**la planche d'un wizard** (§24) se dessine step par step. Le wizard est
ainsi la forme vécue du scénario, la planche sa forme imprimée, le
parcours guidé (§19) sa forme lue.

**La proposition de l'étape 5** *(le rang 1 — en proposition, à
arbitrer point par point)* :

1. **Où se déclare le persona** — *acquis (D1200)* : **sur le groupe**,
   dans `groups.yml` — la clé `persona:` porte le prénom fictif
   (`name:`), le rôle (`role:`) et ce qu'il vient faire (`description:`)
   — les clés validées, D1219 ; **le groupe porte
   `description:`, le persona l'emploie par défaut et la surcharge par
   la sienne s'il en a une** ; des textes par langue (D1101) ; le
   persona est le visage documentaire du groupe, ses droits sont ceux
   du groupe, rien ne se déclare deux fois ; un groupe sans `persona:`
   a un persona généré, nommé par le groupe (« un membre de
   `commercial` ») — la complétude le compte (un texte pour le lecteur
   manque, D1182). La voie `documentation.yml` est écartée.

   ```yaml
   # groups.yml (D1200 ; les clés name/role sont miennes)
   commercial:
     degree: user
     description: Les commerciaux — la saisie des commandes et le suivi des livraisons.
     persona:
       name: Camille
       role: Commerciale sédentaire
       description: Elle saisit les commandes de ses clients et suit leurs livraisons.   # surcharge celle du groupe
   ```

2. **La part générée** — *acquis (D1201 — « les actes de base dans le
   tour »)* : pour chaque persona, **le tour de ses écrans**
   (D1187 — ses modules, ses entrées de menu dans l'ordre, chaque écran
   avec son masque), le squelette ; **un scénario par wizard** qu'il peut
   atteindre (D1130 — le `title:` du wizard est le but, ses steps les
   étapes, ses opérations les actes, chaque step avec l'image de son
   écran) ; les actes de base que ses droits permettent — créer,
   consulter, modifier, supprimer, mener un cycle d'états — ne font pas
   des scénarios à part : ils sont dans le tour, à l'écran où ils se
   jouent.

3. **La part écrite** — *acquis (D1202–D1204)* — **les scénarios métier** du concepteur, en
   Markdown, versionnés (D1156), **interprétés par Syncytium** : la
   fréquence, les étapes — chacune reliée à l'écran ou à l'opération
   par son adresse (D439/D566) pour que Syncytium y mette le lien et,
   sur la planche, l'image de l'écran —, les étapes hors de
   l'application, les encarts (« ne pas… »). **La forme — acquise
   (D1202)** : dans `documentation.yml` de la version, `scenarios:` par
   groupe ; **chaque scénario a un nom** (sa clé), **un `title:`** (le
   but) **et une `description:`** qui référence son Markdown ; **le
   multilingue porte sur `title:` et `description:`** (par langue,
   D1101 — un fichier par langue ; **un fichier qui manque dans une
   langue de la version est une erreur d'ingestion, sans bascule sur
   la langue par défaut** ; le nom des fichiers est libre — un
   sous-dossier par langue, ou `<scénario>.<langue>.md` comme dans les
   cas d'usage, D1210). **Le lien d'une étape peut porter
   des paramètres** liés au contexte du scénario (D1203) : filtrer une
   liste, affecter des valeurs sur un écran — la page et la planche
   montrent l'écran dans cet état (ma forme : `?champ=valeur&…` à la
   suite de l'adresse).

   ```yaml
   # versions/production/v1.0.0.0/documentation.yml (D1202)
   scenarios:
     commercial:
       telephone:
         title: Répondre à un client sur la disponibilité d'un article
         description: ~{documentation/scenarios/commercial/telephone.md}
   ```

   **L'exemple**, sur l'entrepôt (cas 5 — `languages: [fr]`, les textes en
   texte simple, D1101) ; **les conventions du corps Markdown —
   acquises (D1204)** : une ligne « Quand » dit la fréquence ; les
   étapes sont la liste numérotée ; **un lien Markdown dont la cible est
   une adresse**, paramétrée ou non, relie l'étape à l'écran ou à
   l'opération — le composant cité entouré sur la planche ; une étape
   sans adresse est hors de l'application ; une citation `> **À ne pas
   faire**` fait l'encart ; le titre vient de `title:`, pas du fichier.

   ```yaml
   # groups.yml — le persona du groupe (D1200)
   commercial:
     label: Commercial
     description: L'administration des ventes — les clients et les commandes de vente.
     persona:
       name: Camille
       role: Commerciale sédentaire
       description: Elle répond aux clients sur leurs commandes et sur la disponibilité des articles.
   ```

   ```markdown
   <!-- documentation/scenarios/commercial/telephone.md -->
   Quand : plusieurs fois par jour, au téléphone, le client en ligne.

   1. Ouvrir [les commandes en cours du client](commande.commande_vente?client=DUPONT&statut=en_cours) :
      les lignes en retard en premier.
   2. Ouvrir la commande concernée et lire [la ligne](commande.ligne_vente) : la quantité
      commandée, la quantité expédiée, le délai d'expédition.
   3. Ouvrir [les niveaux de stock](stock.niveau) de l'article : le stock physique par
      dépôt et par emplacement, les lots et leur péremption.
   4. Si le stock ne couvre pas la ligne, consulter [le pilotage du stock](stock[pilotage]) :
      les entrées attendues du mois.
   5. Donner la réponse au client, et noter l'engagement pris dans l'ERP — l'entrepôt ne
      s'écrit pas.

   > **À ne pas faire** : promettre une date d'expédition d'après le seul stock physique —
   > un lot périmé n'est pas livrable, le pilotage le signale.
   ```

   La planche de ce scénario : le titre, cinq étapes, quatre images
   d'écran — la liste filtrée, la ligne, les niveaux, le tableau de
   bord — et l'encart ; sur une page.

4. **Les trois formes d'un scénario** — *acquis (D1205)* : **lue** — le
   texte du chapitre 4 de §6 ; **vécue** — le wizard, quand le scénario
   en est un (un scénario écrit n'a pas de forme vécue, sauf à devenir
   un wizard) ; **imprimée** — la planche (§24), une à trois pages,
   synthétique, un enchaînement d'écrans et d'actions, générée pour
   tout scénario dont les étapes citent des écrans ; et **le tour
   complet à la demande** de l'utilisateur. **La planche se régénère
   avec la version** — les écrans changent, les images suivent ; un
   scénario écrit dont une adresse ne résout plus est une erreur
   d'ingestion (D805). **Un scénario écrit peut citer un wizard** par
   son adresse (`[@nom]`) : la planche en reprend les étapes à cet
   endroit, sans que le concepteur les réécrive.

5. **Le plan du chapitre 4** — *acquis (D1206)* — par persona, dans
   l'ordre des groupes de `groups.yml` : **qui il est** (le `persona:`,
   sa description ou celle du groupe) ; **ce qu'il voit** (ses modules,
   ses entrées de menu dans l'ordre du menu — ses droits en clair, le
   « mes droits » servi dedans) ; **ses scénarios** — ceux des wizards
   qu'il atteint, dans l'ordre du menu, puis ceux du concepteur, dans
   l'ordre de `scenarios:` — chacun avec le renvoi à sa planche, la
   planche renvoyant au scénario (D1186) ; les scénarios qui traversent
   les modules s'y lisent de bout en bout (D1185). **Un groupe
   contenant** (D1099) a son persona et son tour, renvoie aux scénarios
   de ses constituants sans les répéter, et ne porte en propre que ses
   scénarios écrits. **Les groupes au degré `administrator`** ont leur
   persona ; leurs scénarios d'administration relèvent du guide
   d'exploitation (§17), la fonctionnelle ne leur donne que ce qu'ils
   font comme utilisateurs.

6. **La déclinaison** — *acquise (D1209–D1210)* — **sur le véhicule
   (cas 3) et la banque (cas 4)** (D1207 — « l'entrepôt n'est pas le
   plus adapté pour démontrer l'intérêt de la documentation sur les
   scenarii » ; la déclinaison écrite sur l'entrepôt le 11/10 est
   écartée) : le véhicule — le groupe `foyer`, Paul, quatre scénarios,
   la planche de l'achat à crédit sous filigrane beta
   ([usecases/03_vehicule.md](../usecases/03_vehicule.md)) ; la banque —
   Léa par langue, quatre scénarios en trois langues, la planche du
   virement ([usecases/04_banque.md](../usecases/04_banque.md)) ; dix
   frottements arbitrés. Les deux cas sont des
   mono-postes (`authentication: none`, D759) : **ils déclarent leur
   groupe dans un `groups.yml` minimal pour y porter le persona** —
   « en utilisant un group, nous rentrons dans le standard » (D1208 ;
   mes lectures : le groupe `foyer`, l'utilisateur par défaut y
   appartient, le degré `administrator`).

## 23. La maintenance, les contrôles et la supervision (D1128) *(le rang 8 — acquis, D1489–D1496 : les usages, les risques, les améliorations ; la complétude en §20)*

**« Cette documentation est à compléter avec des opérations de
maintenance, de contrôles ou de supervision incluant quelques aspects
que nous avons déjà évoqués comme les optimisations ou les usages les
plus fréquents, les moins utilisés ou les non utilisés. »** (l'auteur,
le 05/10/2026 — la dixième pièce ; il garde la possibilité d'en
ajouter d'autres.)

**La supervision des usages — acquis** (D1489, le rang 8, l'étape 2 :
« sur les différentes lectures, je ne vois rien d'autres à ajouter. Cela
reflète ce que nous avons déjà partagé ») :

1. **Un indicateur par type de composant**, tiré de la télémétrie, rien
   de nouveau à collecter (la méthode de D1158) : **l'entité** — les
   lectures et les écritures (D39), le nombre de lignes ; **le champ** —
   la diversité des valeurs (D38, D46, D48), le champ jamais renseigné ;
   **l'énuméré** — le compteur de chaque valeur (D1155), la valeur jamais
   choisie ; **la surface** — les ouvertures, l'écran jamais ouvert ;
   **l'opération** — les déclenchements, la part de refus de validation,
   l'opération jamais déclenchée ; **l'édition et l'export** — les
   documents produits ; **l'API** — les appels par entrée et par compte
   technique (D40). D'où **les trois listes**, sur une période : les plus
   fréquents, les moins utilisés, les non utilisés.
2. **Trois lieux, aucune notification nouvelle** : l'usage de chaque
   composant dans sa page de documentation, comme les données dans celle
   des champs (D1155, D1168) ; **le chapitre d'ensemble** de la
   documentation 7, les trois listes par module ; le tableau de bord des
   usages (D38) et la synthèse périodique (D738) de la télémétrie,
   inchangés. La documentation 7 est une lecture, elle ne pousse rien.
3. **La part de chaque lecteur** : dans la page d'un composant, l'usage
   suit les droits du lecteur (D1139–D1147) — chacun voit l'usage de ce
   qu'il voit ; le chapitre d'ensemble se sert **à partir de `manager`**
   (comme les indicateurs du support, D1377) — le responsable métier y
   lit ce que son équipe emploie, le décideur ce que l'application rend,
   le concepteur ce qu'il doit faire évoluer ; l'administrateur y lit la
   charge, non les usages métier.
4. **La période** : les compteurs gardés au jour (D39) ; le lecteur
   choisit — sept jours, trente jours, douze mois —, **trente jours par
   défaut** ; « non utilisé » se mesure depuis la première ingestion de
   la version (D326) quand elle a moins d'un an, sinon sur douze mois —
   un écran saisonnier n'est pas un écran mort.
5. **Aucun seuil absolu** : « les moins utilisés » sont le bas du
   classement, le dernier dixième ; « non utilisés », zéro sur la
   période ; le classement suffit à l'analyse. Les seuils de la
   télémétrie restent où ils sont.

**L'analyse des risques — acquis** (D1490, le rang 8, l'étape 3 : « Je
confirme les cinq lectures ») :

1. **Le principe** : un risque est **un fait mesuré par l'instance, mis
   en regard d'un choix du concepteur**. Le chapitre ne découvre rien
   que la télémétrie, le journal et la reprise ne mesurent déjà : il
   rassemble et il place. Chaque risque dit quatre choses — **la mesure,
   sa lecture, où il se traite, le conseil**. Il ne décide jamais de ce
   qui est un risque pour le métier (comme D1319 pour le réglementaire)
   et n'agit jamais, le conseil reste consultatif (D45).
2. **Six familles**, dans l'ordre où elles pèsent sur une version :
   **la version** — le rapport du dernier dry-run de migration (D7–D9),
   les écarts de la version suivante qui touchent la structure (§9),
   les versions dépréciées encore appelées et par quel compte technique
   (D742, D40) ; **la reprise** — les anomalies et les rejets des
   passages, leur tendance, la couverture (migration.md) ; **les
   données** — les validations qui échouent le plus, par règle et par
   champ, les volumes par entité et leur croissance, les calculés sur
   les volumes et les listes lentes (D985, D1012) ; **la sécurité** —
   les refus de droits et les pics (D43), les tentatives refusées, les
   CVE à traiter (D1451) ; **l'infrastructure** — les dépendances du
   core et des hooks, leur version et leur licence (D924, D1432), la
   disponibilité et la charge (D1453) ; **la continuité** — l'état du
   passif et son retard (D731), la dernière sauvegarde et sa dernière
   vérification (D1450), ou « non disponible » quand rien n'est déclaré
   (D1476) : l'absence de sauvegarde est alors un risque nommé.
3. **Le chapitre renvoie, il ne répète pas** : la fiche du guide pour
   le geste (§17), le D.A.T. pour ce qui est connecté (§28), le registre
   réglementaire pour les traitements (§18), la complétude (§20) pour la
   documentation elle-même — son manque est un risque d'exploitabilité
   (D1480).
4. **Au dépôt et à l'instance** : au dépôt, le cadre et ce que la
   configuration seule permet — les dépendances et leurs licences, les
   volumes déclarés, les écarts entre versions, la continuité déclarée
   ou non ; à l'instance, les mesures s'ajoutent, datées, sur la
   période de l'étape 2.
5. **Les lecteurs** : la même règle que les usages (D1489, confirmée
   D1493 — « les usages et les risques restent servis à partir du
   manager … le concepteur ou l'administrateur n'a pas toujours la
   vision métier ») — le chapitre se sert à partir de `manager`, chacun
   y voit ce que ses droits lui montrent ; l'infrastructure, la sécurité et la continuité
   sont la part de l'administrateur, les données et la version celle du
   concepteur et du décideur.

**La recherche d'améliorations — acquis** (D1491–D1495, le rang 8,
l'étape 4) :

1. **Le principe** : une amélioration est **une proposition, jamais un
   acte** — le chapitre dit ce que les mesures suggèrent de changer dans
   la configuration, le concepteur décide au dépôt, hors de
   l'application (D45, D739). Chaque proposition dit quatre choses : le
   fait qui la fonde, la suggestion avec la clé qu'elle touche, le gain
   attendu, le composant concerné.
2. **Quatre sources, quatre familles** : **alléger** — depuis les usages
   (§23, l'étape 2) : le champ constant, candidat au retrait (D46 — le
   ratio de cardinalité, pondéré par D38, le signalement opt-in de
   D49) ; le domaine surdimensionné, à resserrer (D48) ; la valeur
   d'énuméré jamais choisie ; l'écran jamais ouvert, l'opération jamais
   déclenchée, le rapport jamais produit ; **enrichir** — depuis le volet
   conseil de la télémétrie, tel qu'elle le produit (D45, D315–D319,
   D739) : l'entrée composite, l'agrégat, le champ calculé que les
   séquences d'appels font émerger, les conseils au consommateur de
   l'API ; **les demandes** — depuis `_assistance` (D1363–D1374) : les
   demandes d'évolution par statut, celles qui reviennent le plus, par
   écran ; **les questions sans réponse** — depuis l'assistance aussi :
   les questions ouvertes, et l'écran qui en suscite le plus, l'écran à
   améliorer (§25).
3. **Une vue calculée, datée** (D1491, D1494 : « La proposition porte
   une date de début qui accompagne la proposition. Les propositions
   sont aussi classées par date d'antériorité » ; « Une proposition peut
   apparaître et disparaître sans intervention de la configuration … Si
   après une certaines périodes, le comportement réapparaît, la
   proposition peut à nouveau réapparaître aussi ») : la proposition
   vit avec le fait — le champ retiré, le statut qui se remet à
   bouger, la demande livrée la font disparaître ; sa date de début est
   celle de l'apparition courante, une réapparition porte une nouvelle
   date ; la plus ancienne en tête ; aucun autre état, rien n'est gardé
   d'une proposition disparue ; le concepteur ne marque rien dans
   l'application, son geste est au dépôt.
4. **Trois lieux, aucune notification nouvelle** : la proposition sur
   la page du composant qu'elle concerne — le champ dit « candidat au
   retrait » comme il dit sa diversité (D1168) — ; le chapitre
   d'ensemble de la documentation 7, par famille et par module ; la
   synthèse périodique de la télémétrie (D738) inchangée.
5. **Les lecteurs** (D1492–D1493 : « La recherche d'amélioration est à
   porter au niveau de l'administrateur, pas du manager … le concepteur
   est plus à même de définir la priorité ou le risque ») : le chapitre
   se sert au degré **`administrator`** ; le concepteur le lit au dépôt
   par `syncytium document`, dans sa sandbox (D1353) ou par un compte
   administrateur ; l'administrateur et le concepteur voient avec les
   responsables métier pour apporter les améliorations recommandées ;
   sur la page d'un composant, la proposition ne paraît qu'à
   l'administrateur, la diversité elle-même restant visible (D1155).
   **Trois chapitres, trois lecteurs** (D1493) : les usages et les
   risques à partir de `manager` — la vision métier —, les améliorations
   à `administrator` — la configuration.

*Mes propositions d'origine* — la pièce où la documentation cesse de décrire pour
**mesurer et conseiller** ; ses opérations de maintenance s'expliquent
au guide d'exploitation (§17, D1134), elle en garde l'analyse — nourrie
par la troisième source (§8, D334)
et par la télémétrie ([telemetry.md](telemetry.md)) ; elle n'existe
qu'avec l'instance — au dépôt, elle se montre vide, avec son cadre.

- **La supervision — les usages.** Par entité, les compteurs de
  lecture et d'écriture (D39) ; par champ, la diversité des valeurs
  (D38, D46/D48) ; par écran et par opération, la fréquence d'emploi ;
  par API, les compteurs et les acteurs (D40). D'où **les plus
  fréquents, les moins utilisés, les non utilisés** : les entités
  jamais écrites, les champs jamais renseignés, les valeurs d'énuméré
  jamais choisies, les écrans jamais ouverts, les opérations jamais
  déclenchées — le tableau de bord pour l'exploration, la synthèse
  périodique pour l'alerte (les canaux de D44, D733/D738) ; **et, dans
  la documentation même, l'usage de chaque composant là où il est
  décrit** — le module, l'écran, le rapport, l'opération (D1168,
  comme D1155 pour les données).
- **Les contrôles.** La complétude de la documentation (§20) — la part
  du concepteur, non de l'administrateur (D1480) ; la
  couverture et les compteurs de la reprise
  ([le module `_migration`](syncytium/10-administration/09-migration.md)) ; les validations qui échouent le plus
  ; les versions servies, leur épinglage (D98/D99) et l'appel d'une
  version dépréciée (D742) ; les refus de droits journalisés (D43).
- **Les optimisations.** Ce que les mesures suggèrent, en conseils —
  jamais en actes (le volet conseil, D45) : le champ constant, candidat
  au retrait (D46) ; le domaine surdimensionné, à resserrer (D48) ; les
  calculés à matérialiser et les agrégats à pousser au storage
  (D985/D1012) ; les listes lentes et les champs à indexer (*ma
  lecture*, à l'architecture).
- **La maintenance — les opérations.** Le nettoyage (D1073), la
  rotation du chiffrement (D1079/D1080), la copie d'un environnement
  (`syncytium copy …` — D1080), la promotion d'une
  version (D340), la relecture complète de la reprise
  (`reset_coverage` — D943), la restauration d'un enregistrement (D171)
  ; pour chacune : quand, qui, comment, la trace.

*À trancher* : les seuils (la calibration de telemetry.md) — la part de
chaque lecteur et la périodicité sont tranchées (D1489).

## 24. Les modes opératoires imprimables (D1129) *(fondus dans §22 — D1188 ; la planche elle-même, en proposition)*

**« Des planches imprimables en A4, sur une page, affichables sur un
bureau, dans un classeur… tous mes utilisateurs n'exploitent pas
toujours l'aspect digital et le papier est une source de formation et
un support pédagogique riche en explication. »** (l'auteur, le
05/10/2026 — l'exemple : ses planches pour DSP Gestion, « la création
d'un client », « la mise à jour des tournées ».)

**Fondus dans les scénarios des personas** (D1188 — « les modes
opératoires peuvent être fusionnés avec les personas. La particularité
est de condenser les propos dans des documents d'une planche (1, 2 ou 3
planches si ce besoin). Elles doivent rester synthétiques et montrer un
enchaînement d'écrans et d'actions. ») : la planche n'est plus un
chapitre de la documentation fonctionnelle mais **la forme condensée
d'un scénario** (§22) — une à trois planches, synthétiques, un
enchaînement d'écrans et d'actions ; ce qui suit décrit la planche
elle-même.

**Ce qu'est une planche**, d'après l'exemple : une page, en paysage ;
**un titre** rouge — le but, et quand on le fait (« une fois par jour en
fin de journée ») ; **des étapes numérotées**, en gras, le numéro en
rouge ; **sous ou à côté de chaque étape, la capture de l'écran** où
elle se joue, **le bouton ou le champ qui compte entouré de rouge** ;
**des flèches** d'une étape à la suivante ; **un encart** pour ce qu'il
ne faut pas faire (« ne pas modifier le nom, le prénom, l'adresse ici —
le faire dans l'application seulement »). La procédure **traverse les
outils** : le logiciel de gestion, l'application, l'outil de tournées.

*Mes propositions.* **La planche est la forme imprimable d'un scénario
d'utilisation** (§22) : un persona, un but, des étapes. **Ce que
Syncytium génère** — pour chaque scénario dont les étapes sont dans
l'application : le titre (le but, la fréquence), les étapes dans
l'ordre, et pour chacune **l'image de l'écran, rendue par Syncytium
lui-même** — l'écran généré se dessine, il n'y a pas à le photographier
—, le champ ou l'opération de l'étape mis en évidence, le libellé et le
`hint:` comme texte de l'étape, **les avertissements tirés des
validations** (leur `message:` — D1116) et des `hint:`. **Ce que le
concepteur écrit** : les étapes hors de l'application (les fichiers
complémentaires — D1122), les encarts métier, l'ordre des scénarios
dans le classeur. **La forme** : une page A4 paysage par scénario, en
PDF (D53/D187), au gabarit stable — le même pour toutes les planches
d'une application, décrit comme un `template` (D1143, §12 — la
dimension de page en paysage, le logo, le cartouche) ; le rendu dépend
de l'architecture (D1126). *À
trancher* : le gabarit unique ou déclinable ; la planche aussi dans
l'application (le « ? » d'une opération ouvre sa planche) ; ce qui se
régénère quand la version change (les écrans changent, la planche
suit — l'écart D1112 la signale). **Un wizard donne sa planche sans
rien écrire** (D1130, §22) : ses steps sont les étapes, chaque step
son écran.

## 25. L'assistance — les questions, les réponses, les commentaires (D1132) *(fondu dans §26, chapitre 3 — D1367 : la question est un type de support)*

**« Concernant la F.A.Q., cela peut se transformer en fonctionnalité
proposée par le socle. Mon idée est de permettre aux utilisateurs
d'exprimer une question à partir d'un écran ou d'une fonctionnalité et
de laisser le concepteur ou un responsable métier y répondre, rendant
ainsi la question disponible et ouverte aux différents outils. Cela
pourrait être ouvert également à des commentaires qui viendraient
enrichir le dialogue et la collaboration autour d'un outil et de son
fonctionnement. En intégrant ces éléments au socle, et en paramétrant
la mise à disposition de cette fonctionnalité, nous gérons sous
Syncytium une richesse qui pourrait être traitée simplement. »**
(l'auteur, le 06/10/2026)

**Acquis.** La F.A.Q. n'est pas un texte rédigé : c'est **une
fonctionnalité du socle**. L'utilisateur pose sa question **depuis
l'écran ou la fonctionnalité** où elle lui vient ; **le concepteur ou
un responsable métier répond** ; la question répondue est **disponible
et ouverte aux différents outils** ; **des commentaires** enrichissent
le dialogue ; **la mise à disposition se paramètre**.

*Mes propositions.*

**Un module interne du socle** — `_assistance` (le préfixe des modules
internes, D1029 ; le nom est mien), à côté de `_migration` et `_chat` :
aucune configuration ne le déclare, il naît avec le moteur et s'active
par paramétrage. **Son modèle**, trois entités, en esquisse :

```yaml
question:
  description: Une question posée depuis un écran ou une fonctionnalité
  label: "{titre}"
  identity: numero
  states: statut
  fields:
    numero: integer
    ancre: text                  # l'adresse de ce qui est questionné (D566)
    titre: text[..120]
    texte: text
    auteur: _administration.utilisateur
    date: datetime
    statut: { type: enum, values: { ouverte: { label: Ouverte }, repondue: { label: Répondue }, close: { label: Close } } }
    reponses: list of reponse
    commentaires: list of commentaire
reponse:
  fields: { auteur: _administration.utilisateur, date: datetime, texte: text, retenue: boolean }
commentaire:
  fields: { auteur: _administration.utilisateur, date: datetime, texte: text }
```

**L'ancre** est l'adresse universelle (D566) — le module, l'entité, la
liste, le formulaire, le champ, l'opération, le wizard : elle donne à
la question sa place dans l'aide en place et dans la documentation.

**Les droits** (D699, D1099) : poser et commenter — tout utilisateur
qui voit l'ancre (une entité invisible ne reçoit pas de question) ;
répondre et clore — le degré `manager` (le responsable métier) ou
`administrator` (le concepteur) ; retenir une réponse — l'auteur de la
question ou un répondant ; la question ouverte est visible de son
auteur et des répondants, la question répondue de tous ceux qui voient
l'ancre.

**Les surfaces** : depuis l'écran, le « ? » (le masque, §7) montre les
questions répondues de l'écran et le bouton « poser une question » ;
pour les répondants, la liste `_assistance[questions]`, les ouvertes
d'abord ; les notifications (D108) — aux répondants à chaque question,
à l'auteur à la réponse.

**Ce qu'elle nourrit** : la documentation fonctionnelle — la F.A.Q. de
chaque écran, générée des questions répondues (la troisième source
s'élargit, D334 : les données de l'instance comprennent ce que les
utilisateurs demandent) ; le chat (D957) — les questions et les
réponses entrent dans sa connaissance, sous les droits ; la
supervision (§23) — non la complétude, D1478 — les questions sans
réponse, les écrans qui en suscitent le plus : l'écran qui pose question est l'écran à
mieux documenter ; les scénarios et les planches (§22, §24) — une
question fréquente appelle une planche.

**Le paramétrage** : une clé `assistance:` à l'environnement (ou au
projet — à trancher) : `enabled`, les groupes qui répondent (défaut :
les degrés `manager` et `administrator`), la rétention. Les questions
portent le nom de leur auteur : `rgpd:` au socle, l'anonymisation au
départ de la personne (D696).

*À trancher* : le nom du module ; actif par défaut ou non ; une réponse
retenue ou plusieurs ; les commentaires sur une question close ; la
question anonyme ; la F.A.Q. dans la documentation du dépôt — les
questions vivent à l'instance, le dépôt la montre vide (le frottement 9
du tiny) ou l'exporte.

## 26. Le projet et le support *(le rang 4 — acquis, D1347–D1391 : la page des versions, le dépôt et le core, le support dans l'application, le support ; la déclinaison sur l'entrepôt, D1382)*

**La huitième documentation** (D1133) : le cycle de vie des versions,
les notes et ce qui change, le dépôt du client, signaler et demander,
le support ; l'assistance (§25) en est le pendant dans l'application.
Ses lecteurs : le dirigeant, l'administrateur, l'utilisateur (§3,
D1154). **Elle est portée par l'application, comme toute
documentation** (D1348 : « la documentation, dans son ensemble, est
portée par l'application. Seule la documentation de Syncytium
lui-même, la spécification du projet Syncytium que nous menons est
portée par le dépôt de Syncytium. ») — *mes lectures, confirmées
(D1351, D1353)* : la
maison de toute documentation générée est l'application, la page des
versions comme les autres ; le dépôt du client (D336) porte la
configuration, jamais la documentation générée ; les fichiers de la
commande `syncytium document` (D1167, le canal 2 de §21) sont un
produit — une édition, un essai —, non une maison ; **le concepteur
sans compte (D1153) lit par ces fichiers, ou dans son propre
environnement — la sandbox (D907) ou le local** (D1353 : « a et c »,
le compte `reader` qu'on lui donnerait écarté) ;
`docs/` du dépôt de Syncytium porte la spécification du projet, le
rang 10 (D1316).

### 1. La page des versions (D1347)

**Ce qu'elle liste** : toutes les versions que le projet connaît, dans
les quatre dossiers (D340 ; rien ne s'efface, D345), du numéro le plus
haut au plus bas — le numéro, le statut, l'environnement que le statut
implique (beta sur le staging, production sur la production), les
langues, les notes de version écrites (D808, D1096) ; rien de plus sur
les environnements, qui sont au guide d'exploitation (D1251) ; **et,
D1349 : « les ressources, les droits, les auteurs et les liens vers les
droits »** — **les droits d'auteur, non les droits et privilèges**
(D1352 : « erreur liée à une homonymie, "les droits" Vs "les droits
d'auteur" » ; D1354 : « Non, je faisais mention aux droits
d'auteur » ; confirmée, D1355) : la page nomme **les
titulaires des droits d'auteur** — ceux de l'application, sa
configuration (l'entreprise, le concepteur), et ceux de chaque
ressource embarquée (`resources/`, D803 : les icônes, les images, les
polices), **avec leur `credit:` — l'auteur et le lien** (D1384) ; **les
auteurs**, les personnes qui ont écrit la version (D1153 ne nomme que
le concepteur du projet, `author:`) ; Syncytium dit les siens. Les
clés (D1355) : `copyright:` au projet (`syncytium.yml`, à côté
d'`author:` et `contact:`), `authors:` à la version ; pour les
ressources, le `credit:` de D803 suffit (D1384) —
[configuration.md](syncytium/01-configuration/README.md) §3.1 et §3.4. Les droits
d'accès restent à la documentation des droits
([rights.md](syncytium/07-securite/README.md)). **Les
passages** : les transitions de D344–D345 — beta vers production,
production vers dépréciée ou interdite, beta vers interdite ; **les
dates d'ingestion et de promotion, lues au registre des versions de
l'instance** (D1350 — D326, D344 ; la page vit dans l'application,
D1348). **L'état, jamais
l'échéance** (D742 — le « Sunset » du plan se lit comme la
dépréciation, un état porté par la version, en trois temps, D650) : une
dépréciée « encore appelable, remplacée par la x », une interdite
« retirée » ; l'intention de dépréciation se lit sur la production,
comme l'« à venir » de §9 (D1285). **La documentation de chacune**
(D1123–D1124) : pour une version active, le lien vers ses
documentations, la plus élevée par défaut ; pour une dépréciée, l'avis
et la liste des actives par leurs notes ; pour une interdite, le même
avis, ses notes conservées pour mémoire (D345). **Ce qui change** : les
notes écrites, l'évolution fonctionnelle (D1112), puis, calculé, le
résumé des écarts de §9 en mots et par module — tant de champs ajoutés,
renommés, retypés, supprimés, dépréciés —, le renvoi au dictionnaire
pour le détail ; sur la production, l'« à venir » des beta ; la suite
des pages fait l'historique par concaténation (D808). **Où elle se
lit** : dans l'application, pour tous les degrés, `reader` compris (D1348) — la
version courante de l'environnement et ses notes, puis la liste ;
notifiée à la promotion par `notify: release`, les notes et ce qui
change (D1167). Aucune clé nouvelle de configuration.

### 2. Le dépôt et le core (D1356–D1362)

**Le dépôt** : la configuration vit dans un dépôt distinct du projet
Syncytium (D336), versionné par le client. **Aucune clé ne le pointe**
(D1356 : « La documentation n'a pas besoin de décrire dans une clé qui
pointe le repository. Cela est porté par l'outil de gestion du code
source (git, scion,...). Si la documentation veut l'exposer, cela peut
être porté dans la documentation générale du projet. ») — ma
proposition `repository:` retirée ; *ma lecture* : le concepteur qui
veut nommer le dépôt l'écrit dans la présentation générale (§6,
chapitre 1). **Comment il se versionne, calculé** (D1357) : le dossier
des versions et ses quatre statuts (D324, D340) — déposer une version
dans un dossier est le geste, l'ingestion porte le statut (D344) ; par
version, l'arbre des fichiers tel que l'ingestion l'a lu, les fichiers
atteints par `~{…}` (D1082), rien d'autre. **Les fichiers après
ingestion** (D1357) : le moteur ne les réécrit jamais (D331–D332) et ne
les relit pas (D327) ; la documentation le dit en une phrase — ce qui
est servi est la version ingérée, modifier un fichier n'a d'effet qu'au
dépôt d'une nouvelle version, le build au moins (D326) ; le registre
des versions essayées (D326) complète la page des versions — les essais
refusés et leur cause, à l'instance. **Le core, nommé par `from:`** :
`from: Syncytium-1.0`, la première clé (D1083) ; D1358 : « La version
du format est utilisée par un utilitaire pour récupérer le core,
ingérer la configuration, créer l'instance et mettre à disposition la
suite d'outils qui facilitera l'exploitation du projet. » ; D1360 :
« "Syncytium init" est la commande. La documentation dit le format et
le format de la documentation va dépendre la capacité du core à
interpréter la configuration. » ; D1361 : « Le from: porte la version
du core de Syncytium. Syncytium-1.0 dispose de son moteur
d'interprétation de la configuration et de sa conversion en
documentation. Une version Syncytium-2.0 dispose aussi de son moteur
d'interprétation et de sa propre conversion (pouvant tenir une
évolution de la version 1.0) » — **`syncytium init`**, l'amorçage,
hors du moteur : il lit `from:`, récupère ce core, ingère la
configuration, crée l'instance et installe la suite d'outils (les
commandes du moteur, D1080, D1167) ; **la documentation est celle du
core nommé** — son moteur d'interprétation, sa conversion ; la
documentation 8 dit le core qui sert la configuration. *Ma lecture* :
changer de core est un geste du concepteur — `from: Syncytium-2.0` —,
le core 2.0 tenant l'évolution depuis la 1.0, la conversion à
l'ingestion (D331) ; un core inconnu « n'existe pas » à l'amorçage,
l'écho de D330 ; l'outil de mise à niveau est un outil du concepteur
(D332), au rang 5 ; le détail de l'utilitaire au guide d'exploitation
(§17, le rang 7) — confirmé, D1362. **L'adresse
du dépôt, lue depuis le dossier** (D1359 : « L'adresse du dépôt est
portée par le dossier qui contient le projet. Les commandes git
permettent de trouver facilement le dépôt d'origine. Si elle est
accessible, elle est publique. Sinon, pas de mention sur l'origine du
dépôt. ») — *ma lecture* : le moteur lit l'origine du dossier, le
remote ; si elle répond sans droit, la page la montre ; sinon rien, et
aucun degré à régler — ma proposition « à partir de `manager` »
retirée. Rien ne s'écrit à cette étape.

### 3. Signaler, demander, questionner — le support dans l'application (D1363–D1374)

**Portés par l'application** (D1363 : « Cette étape aborde le
signalement d'une anomalie et la demande d'une évolution. Ces 2
éléments sont portés par l'application dans un mode basique :
enregistrement d'une anomalie ou d'une demande ; liste de messages
(qui, date et message) ; lien vers un ticket (si renseigné) ; statut
de l'anomalie et de la demande. Ces informations sont gérées par
Syncytium via son modèle de données interne ») — mes lectures 2 et 3
du départ écartées : ni bloc `support:` avec des adresses, ni lien
externe depuis le « ? ». **La question de la F.A.Q. est un type de
support** (D1367 : « Une question du FAQ est un type de support, dont
la question et la réponse sont mises au pot commun et ajoutées à la
documentation fonctionnelle. ») — §25 se fond ici. **Le ticket porte
l'ancre de l'écran et, s'il y en a un, l'enregistrement montré**
(D1364 : « l'ancre de l'écran et éventuellement l'id de
l'enregistrement de l'entité porté par l'écran au moment de la
demande »). **Planifiée et livrée portent une version, facultative**
(D1365). *Mes lectures, confirmées (D1374)* : **un module interne du socle**,
`_assistance` (D1368 — le préfixe des modules internes, D1029, à
côté de `_migration` et `_chat`), qui naît avec le moteur ; **son
modèle**, deux entités, en esquisse :

```yaml
ticket:
  description: Une anomalie signalée, une évolution demandée ou une question posée depuis un écran
  label: "{titre}"
  identity: numero
  states: statut
  fields:
    numero: integer
    type: enum[anomalie, evolution, question]
    ancre: text                  # l'adresse de l'écran d'où vient le ticket (D566, D1121)
    enregistrement: _syncytium.record   # facultatif — l'enregistrement montré, de n'importe quelle entité, tous modules ; la racine est virtuelle, son implémentation non décrite (D1364, D1385, D1388–D1391)
    titre: text[..120]
    texte: text
    auteur: _syncytium.user      # l'utilisateur du socle (D1388)
    langue: text                 # la langue de l'auteur — la question et la réponse sont dans sa langue (D1375)
    date: datetime
    statut: enum[nouveau, pris_en_compte, planifie, livre, clos, refuse]   # acquis (D1370)
    version: version             # facultative — la version qui planifie ou livre (D1365)
    gestionnaire: _syncytium.user   # celui qui traite le ticket (D1366, D1369)
    groupe: _syncytium.group     # le groupe destinataire, transmis par la surface (D1372)
    lien: url                    # le lien vers un ticket externe, s'il est renseigné (D1386)
message:
  description: Un message du dialogue autour d'un ticket ; pour une question, la réponse retenue
  fields:
    ticket: ticket
    auteur: _syncytium.user
    date: datetime
    texte: text
    reponse: boolean             # la réponse retenue d'une question — au pot commun (D1367)
    langue: text                 # la langue du message ; la paire retenue se décline par langue (D1381)
```

**Le « ? »** (D1366 : « L'accès au support s'effectue via le (?) -
dernier cet icône, nous commençons à voir quelques points à adresser
(documentation, ticket, ...) ») — *ma lecture* : un menu par surface,
qui se complète au fil des rangs — la documentation de l'écran (§7),
un ticket, une question ; **et une recherche générale** (D1371 : « (?)
couvre aussi une fonction de recherche générale (sur un enregistrement,
un page, une action, ...) ») — *ma lecture* : la recherche de la
fonctionnelle (§6, les compléments du rang 1), depuis le même menu. *Depuis
le 29/11/2026 (D2225)* : la recherche des enregistrements se tient à la
page d'accueil, et s'étend à la documentation quand aucun
enregistrement ne répond ; le « ? » garde la recherche de la
documentation, et s'étend aux enregistrements par des recherches plus
ouvertes que `global_key:` — « Comment créer un nouveau véhicule ? »,
« Peugeot Partner » (D2226). Cette recherche ouverte s'appuie sur les
`searchable:` définis, et le `title:` des entités précise l'écran
associé (D2227) ; leur `description:` y sert aussi, par une forme de
similarité (D2228). **À l'ouverture** (D1366) : le ticket paraît
au profil de l'utilisateur, qui y retrouve tous ses tickets, et en
notification **du groupe que la surface désigne pour ce type** (D1372 :
« un composant gui (wizard, screen, ...) porte 3 propriétés faisant
référence à un groupe pour traiter une anomalie, pour répondre à une
question fonctionnelle ou pour enregistrer une demande d'évolution.
Ainsi, lors de la création d'un ticket, le groupe destinataire est
connu et transmis automatiquement. ») — le bloc, acquis (D1374) :

```yaml
# la surface — un bloc, trois groupes (D1372, D1374)
assistance:
  anomaly: support_technique      # qui traite une anomalie
  question: responsables_metier   # qui répond à une question fonctionnelle
  evolution: direction            # qui enregistre une demande d'évolution
```

héritable par la cascade du module et des settings (D359) ; le
gestionnaire se prend dans ce groupe ; une personne le
prend (`gestionnaire:`, D1369) ; **une alerte régulière, paramétrée au profil**,
informe de l'arrivée d'un ticket ou de l'absence de mise à jour, hors
clos et refus — *ma lecture* : une notification `every:` par
utilisateur (D108/D397, D1167). **La question** (D1367, D1373) : le message retenu porte
`reponse: true` et **se publie quand la question est close** — alors
publique, visible de tous au degré `reader` — et sa paire
question-réponse s'ajoute au chapitre F.A.Q. de la fonctionnelle (§6,
chapitre 5, D1189), ancrée à l'écran ; les anomalies et les évolutions
restent à leur auteur, aux `manager` et aux `administrator`.
**Le chapitre 3 de §26** décrit le mode basique, ses types et ses
statuts ; la liste des tickets vit à l'instance (D1157) ; **une copie
d'environnement emporte `_assistance` avec les données**, comme
`_migration` (D1387, D1078). Le support
(l'étape 4) dit qui répond et dans quels délais.

### 4. Le support (D1375–D1381)

**Un texte écrit, sans engagement** : qui répond et comment le joindre —
un Markdown par langue, versionné avec la configuration (D1156),
référencé par `pages: support:` du `documentation.yml` de la version
(§12) ; **« Ici, nous n'allons pas poser d'engagement »** (D1376) — ni
délais promis, ni réel mesuré contre une promesse. **La langue** (D1375 :
« une question posée est dans la langue de l'utilisateur (langue à
mettre dans le ticket). La réponse aussi. Pour une FAQ, la question et
la réponse sont disponibles dans la langue d'édition. ») — un champ
`langue:` sur le ticket ; **la paire question-réponse se pose dans
une langue, le gestionnaire la décline dans les autres langues, celles
qu'il sait, et la documentation comme l'accès ne sont disponibles que
dans la langue de l'utilisateur** (D1381) — une question close sans
déclinaison dans la langue d'un utilisateur ne lui est pas montrée, ni
dans l'application ni dans la F.A.Q. de sa langue ; mon repli sur la
langue d'origine retiré. **Ce que Syncytium ajoute,
calculé** : la table « qui répond à quoi », lue depuis les blocs
`assistance:` (D1372) — par module et par surface, le groupe des
anomalies, des questions, des évolutions ; et, à l'instance, **les
indicateurs** (D1379 : « La documentation peut comptabiliser les types
et les statuts. Elle présente les indicateurs. Le détails n'apparaît
pas dans le document. ») — les tickets par type et par statut ; **statiques et
dynamiques** (D1380 : « statiques pour montrer le nombre de tickets en
cours par statut, dynamique pour matérialiser le nombre de tickets
ouverts par jour, par semaine ou par mois (selon l'écart entre la date
d'ouverture de l'application et le jour courant) ») — *ma lecture* :
le pas se choisit seul, par jour tant que l'application a moins d'un
mois, par semaine jusqu'à un an, par mois au-delà — confirmé, D1382 ;
la date d'ouverture est celle de la première ingestion (D326). Rien de
plus. **Les degrés** (D1377) : le texte et la table à tous, `reader`
compris ; les indicateurs à partir de `manager`. **La complétude**
(D1377) : un projet sans texte de support est relevé (§20), le chapitre
dit « aucun texte de support » ; une surface sans bloc `assistance:`
hérité n'est pas relevée — le ticket va au `manager` et à
l'`administrator`, le défaut du socle (D1173). **Les tickets ne
quittent pas l'application** (D1378 : « Hors de l'application, hors de
la FAQ, non présent à la documentation. Les tickets et les évolutions
sont portés par l'application seulement. La FAQ dans la documentation
ne diffuse que la question et la réponse (sans précisé les autres
informations). Dans l'application, ces informations sont diffusées. »)
— l'auteur, le gestionnaire, les dates, le statut, les messages se
lisent dans l'application ; la F.A.Q. de la fonctionnelle (§6,
chapitre 5) ne porte que la paire.

*La déclinaison sur l'entrepôt est faite (D1382) ; la colonne 8 de la
matrice est écrite dans les onze artefacts et la matrice d'ensemble ;
le rang 4 est clos (D1383).*

## 27. Le développeur — étendre, enrichir, échanger *(le rang 5 — acquis, D1403–D1425 ; §10 porte le contrat d'API, D1393–D1402 ; la déclinaison sur le tiny et la banque, D1424)*

**La troisième documentation**, celle du technicien et du concepteur
(§3, D1152) : le contrat d'API (§10, l'étape 1), **étendre** — ce que
la version a ajouté au socle et comment en ajouter —, **enrichir** — la
documentation de référence de Syncytium dans celle de l'application —,
**les formats d'échange** (§14 et les webhooks) ; la skill des
consignes pour l'IA (D1224).

### 1. Étendre (D1403–D1409)

**Deux faces** : **l'inventaire**, ce que cette version a ajouté au
socle, calculé depuis la configuration ; **la référence**, comment
écrire un hook, un type, un composant — la documentation de Syncytium,
que l'étape 3 placera, embarquée ou liée. Les quatre familles de
[hooks.md](syncytium/01-configuration/04-version.md#39-hooks--le-mécanisme-des-hooks) — le type, le composant, l'opération, le
connecteur (D1671, D1672, D1702) — et les autres points d'extension.

**La description d'un hook est déclarée, non générée** (D1403 : « la
méthode describe() du hook est probablement décorrellée par rapport à
ce que nous avons déjà fait. Je propose que Syncytium porte une section
"hook:" avec une sous-section par type de hook puis une autre
sous-section par implémentation. Pour chaque hook, une description dans
un md avec l'utilisation de gabarit pour y intégrer les informations de
la configuration éventuelle + une par langue supportée par le hook. »)
— un md par langue, les gabarits de D562 qui y insèrent les
`properties` et la déclaration du hook telles que la version les
règle ; **Syncytium porte une section `hook:`**, une sous-section par
famille, une par implémentation, où ses propres hooks sont décrits de
même, et l'application y ajoute les siens ; **les langues**, la règle
de D1162–D1163 avec l'exemple de l'auteur : « Syncytium gère les
langues [fr, en, es, de]. Tous les hooks portés par Syncytium doivent
obligatoirement disposer des descriptions pour chacune des langues. Un
projet qui gère juste [fr, en]. Les propres hooks doivent
obligatoirement disposer des descriptions pour fr et en seulement. Pas
besoin de traiter es et de. Sinon, c'est une erreur d'ingestion. »
**La fiche écrit la description par langue comme les autres textes**
(D1405) — `description: { fr: ~{documentation.fr.md}, en:
~{documentation.en.md} }`, la forme simple quand la version n'a qu'une
langue (D1101) ; ce qui n'est pas un texte reste
calculé depuis les déclarations du hook — la correspondance
logique-physique du storage (D1255, D1299), la forme en clair d'un type
(D1160) ; le `describe()` de D645 n'écrit plus de texte. Les md des
hooks du véhicule et de la banque, monolingues, sont à compléter à la
déclinaison de ce rang (D1405). Une version sans hook, le tiny : le
chapitre paraît, « aucune extension », et la référence.

**L'inventaire, pour le concepteur** (D1404 : « Pour le concepteur, il
voit tous les hooks présents dans le projet. Syncytium lui indique le
nombre de références du hook dans le projet avec des références vers sa
localisation. ») — par famille, chaque hook : sa fiche, sa description
dans la langue du lecteur, ses propriétés, ses langues, **le nombre de
ses références dans le projet et les renvois vers chacune** — les
champs typés par ce type, les opérations déclarées sur cette
opération, les surfaces qui emploient ce composant, les environnements
qui déclarent ce connecteur (le graphe de D1198, D1263) ; zéro
référence, un hook inemployé, signalé. **Pour le technicien**, le même
inventaire filtré par D1394 : les hooks d'opération qu'il peut appeler ;
les types, les composants et les connecteurs, qui ne sont pas des
actes, paraissent.

**L'entrée d'un hook, par famille** (D1406) — **le tronc commun** : le
nom, la famille, la description dans la langue du lecteur, les langues
portées, la version d'apparition (D1283), les références comptées et
localisées (D1404), **le code par son existence et son emplacement
seuls, jamais son contenu**, dans aucune documentation (D1406, D918) ;
**le type** : la forme en clair, l'élémentaire ou la liste de sa
déclinaison, ses contraintes et son exemple, ses indicateurs, les modes
de recherche admis (D1160, D1297–D1301, D1292), son entrée au glossaire
des types (D1179), les champs qui le portent ; **le composant** : son
visage, ses modes, les types qu'il rend, le résultat des tests du RGAA
critère par critère (D1340), les surfaces qui l'emploient ; **le hook
d'interface** listé à part, en tête de la famille, « code tiers au
navigateur, sous la responsabilité du concepteur » (D918) ;
**l'opération** : son contrat, ce qu'elle lit et écrit, ses paramètres
et leur formulaire d'appel, `degree`, `execution`, `deterministic` et sa
fenêtre (D697, D57, D59, D904), les connecteurs touchés, synchrone ou
asynchrone, et ce qui l'appelle — les entités, les boutons, les
déclencheurs, les suites ; **la fonction** : sa signature, ses types
d'entrée et de sortie, son déterminisme, simple ou complexe pour le
garde-fou (D104), les formules et les règles qui l'appellent ; **le
connecteur** : sa famille et sa classe, ses paramètres sans les valeurs
confidentielles (D944), ses `countries:` (D1345), ce qu'il déclare au
registre, les environnements qui le déclarent, pour un storage le
renvoi au chapitre 3 du dictionnaire ; **le style** : ce qu'il
surcharge du thème (D752–D755), les surfaces qui l'emploient. **Ce qui
demeure calculé** : la phrase par champ d'un type (« une mesure en
kilogrammes, un nombre décimal et son unité »), la correspondance
logique-physique d'un storage — des résultats de l'application du hook
au modèle, que personne n'écrit.

**Les types et les composants personnalisés** (D1407) — **un type
traverse les documentations** : la fiche complète au développeur
(D1406) ; sa forme en clair sur chaque champ du dictionnaire, sans la
notion de hook (D1244) ; son entrée au glossaire des types de la
fonctionnelle (D1179) ; son marquage au réglementaire ; la fiche dit,
en bas, où le type paraît ailleurs. **Le visage** est vérifié à
l'ingestion (D459) : la fiche dit par quoi le type se représente, le
composant d'écran et le gabarit de document. **Le composant** porte le
résultat du RGAA critère par critère (D1340) — ceux qui passent, ceux
qui ne passent pas, ceux qui ne s'appliquent pas ; le réglementaire
(§18) reprend le niveau d'ensemble ; **le concepteur peut écrire, dans
le md du composant, pourquoi un critère ne passe pas et ce qui est
prévu**, montré à côté du critère en échec. **Le hook d'interface**
liste les pages où il est chargé (D918) ; le D.A.T. et le guide
d'exploitation le reprennent. **La complétude** (§20) relève le md
manquant d'un type ou d'un composant ; pas l'exemple générique absent,
le `placeholder:` du champ y supplée.

**Écrire un hook — la référence** (D1408), la documentation de
Syncytium lui-même, six chapitres, un par famille, sur le même plan :
**ce que la famille fait** et quand on en écrit un, les exemples du
socle décrits comme ceux du concepteur dans la section `hook:` (D1403) ;
**le contrat** — la signature, ce que le hook reçoit et rend, les
propriétés de la fiche et leurs valeurs, ce que l'ingestion vérifie et
ses erreurs en clair (D581) ; **ce que le moteur fournit** — la
librairie d'exploration, les noms logiques, la transaction, les droits
et la validation qu'on ne contourne pas (D572, D599), le catalogue des
textes par langue (D1160, D1163), le storage qui fait le nécessaire
pour un type (D1297), les tests du RGAA pour un composant (D1340) ;
**la maison** — la fiche, le md par langue, le code, la chaîne à deux
étages, l'éclatement libre (D644, D777, D809), les langues attendues
(D1162–D1163) ; **essayer** — la sandbox (D907), l'ingestion, la
complétude ; **la forme du code**, le langage, les outils — au domaine
7. **La référence est celle du core nommé par `from:`** (D1361) :
« uniquement ce qui est inclus, pas les versions postérieures depuis
une version donnée » — la référence de Syncytium-1.0 pour un projet en
Syncytium-1.0, rien de ce qu'un core ultérieur ajoute. Son emplacement,
embarquée ou liée : l'étape 3.

**Ce qui s'écrit, et la skill** (D1409) : rien de nouveau pour
l'inventaire — le md par langue et les `properties` existent. **La
skill des consignes pour l'IA** (D1224) a **deux couches**, comme le
catalogue des langues (D1163) : **celle du core**, livrée et versionnée
avec Syncytium-1.0 — la grammaire des clés tirée du méta-schéma (D44),
les règles d'ingestion, les recommandations d'écriture (D1084–D1085,
D1097, D1100), les exemples du socle — ; **le complément de la
version**, généré depuis la configuration — les hooks et les types du
projet avec leur fiche et leur md, le glossaire des termes du métier
(D1180), les conventions du projet — et un texte libre, « ce que l'IA
doit savoir de cette application », `skill:` dans le `documentation.yml`
du projet, par langue (§12) — **« La skill du projet est déclinée par
langue »** (D1472) — **toutes les langues de la version, sinon
l'erreur d'ingestion** (D1474, la même règle partout ; mon « une seule
langue suffit » écarté) ; la couche du core reste dans les langues du
core. L'IA charge les deux. **Le core porte sa
skill ; le projet peut y ajouter un complément, jamais un remplacement
ni une substitution** (D1410) — à la différence du catalogue des
langues (D1163), rien ne se surcharge. La skill se génère
comme le reste, déterministe (D1225) ; elle se lit au concepteur dans
la documentation du développeur et s'exporte en édition machine, un
dossier de fichiers pour l'assistant IA (D1152) ; sa forme, au domaine
7 ; elle n'entre pas dans le contrat d'API du technicien. Le contenu de
la couche du core se détaille à l'étape 3, avec la référence.

### 2. Enrichir — la référence de Syncytium dans la documentation de l'application (D1410–D1411)

**Trois matières de Syncytium, trois sorts** (D1411) : **les textes du
socle**, ce que toute application fait — déjà embarqués dans la
fonctionnelle, le chapitre 2 de §6, bornés à ce que la version emploie
(D1189) ; **la référence du développeur** — écrire un hook (D1408), la
grammaire des clés — **embarquée entière**, non bornée : le concepteur
la lit pour ajouter ce que sa version n'emploie pas encore ; elle
voyage avec le core que `syncytium init` récupère (D1358, D1360), elle
est servie par l'application comme le reste (D1348), dans la langue du
lecteur parmi celles du core (D1162), et ne change qu'avec lui ;
**Syncytium comme produit** — les décisions, l'architecture, l'étude
comparative, le rang 10 (D1316) — **lié, jamais embarqué** : le lien
pointe la version du core, Syncytium-1.0, sur le dépôt de Syncytium,
la règle de D1408 tient ; sans accès au dépôt, le lien est une adresse,
pas un manque. **La couche du core de la skill** (D1409) : la grammaire
des clés tirée du méta-schéma (D44), par niveau, avec les types de
valeurs et la cascade (D359) ; les règles d'ingestion et leurs erreurs
en clair ; les recommandations d'écriture — l'intro avant chaque clé,
les 120 caractères, les propriétés plutôt que les commentaires, les
références `~{…}` et les orphelins (D1084, D1085, D1097, D1100, D956,
D1082) ; les exemples du socle, le tiny en premier (D1026) ; la
référence des hooks ; **le core porte sa skill, le projet n'y ajoute
qu'un complément** (D1410). **Où** : un chapitre « La référence de
Syncytium-1.0 » après l'inventaire ; la console de §10 y renvoie pour
les actes du socle ; l'édition machine emporte la skill ; l'édition
imprimable n'imprime la référence que sur demande, chapitre par
chapitre. **La complétude** (§20) ne mesure rien ici. **Un projet
`private`** (D1151) montre la référence à son concepteur et à ses
techniciens : « Cela montre l'éventail des éléments techniques à
disposition du concepteur. »

### 3. Échanger — les formats d'échange (D1412–D1423)

**Les formats de l'import** (D1412 : « l'import CSV, l'import EXCEL,
l'import ODS ... le format pivot est du CSV. Le fichier EXCEL ou l'ODS
regroupe des onglets où chaque onglet peut être un fichier CSV. ») —
le CSV pivot, un classeur = un onglet par entité (§14). **Deux facettes
du même import** (D1413 : « Nous laissons le choix sans conseil car ce
ne sont que 2 facettes de l'import. ») — le lot de transactions de
l'API (D101) et le fichier ; le chapitre décrit les deux, sans
recommander. **Le gabarit technique** (D1414) — celui de §14, pour le
programme qui produit le fichier : **l'en-tête par les noms** de la
configuration, stables d'une langue et d'une version à l'autre sauf
renommage dit par les écarts (§9) — **l'import accepte les deux
en-têtes**, par libellés dans une langue de la version ou par noms
(D1414 : « nous autorisons les 2 ») ; **une table par colonne** — le
nom, le type en clair tel qu'appliqué, le format de la cellule fixé par
le type et non par la langue (la date en ISO, le booléen `true`/`false`,
le séparateur du décimal), l'obligation, le défaut, les valeurs d'un
énuméré **par leur code**, une référence par la clé de rapprochement de
l'entité cible, la clé de rapprochement de la ligne (D1035, D1171) ;
**les colonnes absentes** — les calculés, les fichiers, les
communications (D236), les champs que le compte ne peut pas écrire
(D1394) ; les colonnes `rgpd:` marquées ; **la ligne d'exemple** par les
placeholders, jamais une donnée ; **le classeur** (D1412) — un onglet
par entité, nommé par l'entité, dans l'ordre des dépendances ; le
gabarit se télécharge en CSV, Excel ou ODS ; **l'export miroir** (D237)
se lit avec le même gabarit, les deux modes et le dry-run rappelés
(D235). **Les webhooks entrants** (D1415), une section par point
d'entrée de la version : **la route et le mode** — `api/<version>/webhook/<nom>`,
get, put, post ou delete (D624, D640) ; **la route porte la version,
sans en-tête de surcharge** (D1415 : « La route porte la version. pas
de surcharge, c'est inutile. ») — une beta s'appelle par sa route ;
**les versions atteignables sont la dernière production et les beta**
(D1416, D1418 : « La dernière version active est la dernière version en
production, ou une des versions beta. » ; « Le n° de la version permet de cibler la version disponible.
si la version n'est pas disponible, une erreur 303 (obsolete) ou 404
sera à retourner ») — fixé par D1417–D1419 : une production dépassée
sert avec les en-têtes de dépréciation, **426** sous la minimale,
**410** rejetée, **404** jamais déclarée ; le même jeu de codes qu'à
l'API, dans la table des erreurs du chapitre en tête ;
**les paramètres**, en en-tête ou à l'URL, par leur nom, leur type en
clair, leur obligation, leur description ; **l'authentification**, la
même que l'API, le porteur (D642, D917), le « pour le compte de » s'il
est admis ; le point d'entrée ne paraît pour un compte que si
l'opération qu'il déclenche lui est permise (D1394) ; **l'opération
déclenchée** (D641, D609) et son contrat, ce qu'elle lit et écrit, son
md ; **la réponse**, synchrone, ou le 202 avec la ressource de suivi
quand l'opération est une tâche (D24, D87) ; les erreurs, celles du
chapitre en tête ; **dans la console**, l'exemple d'appel et le bouton
pour l'essayer sur l'environnement choisi (D1398–D1399), une écriture
demandant confirmation ; **les écarts** — un point d'entrée ajouté,
retiré, ou aux paramètres changés, un écart du contrat (D1401).
**Les webhooks sortants** (D1420), une section par connecteur
`webhook` sortant de la version (D606) : **ce qui sort par lui** — les
notifications dont il est le canal, sur les opérations, les
déclencheurs et `notify:` (D108, D1167) ; l'anomalie d'une tâche lancée
par l'API, renvoyée au déclencheur (D87) ; les opérations dont le
contrat écrit vers lui — chaque émission nommée, avec ce qui la
déclenche ; **le contrat de ce que le technicien recevra**, par
émission — la destination telle que l'environnement la déclare, sans
ses secrets (D944), le mode, le gabarit du message résolu avec des
valeurs d'exemple, jamais une donnée, les champs par leur nom et leur
type en clair, les pièces jointes, la réponse attendue de son système ;
**comment l'authentifier** — le mécanisme par son nom, jamais sa
valeur ; **la clé d'émission, portée par le socle** (D1420 : « Lorsque
le webhook sortant est sollicité, le message est stocké et identifié
par Syncytium. Puis, le message est envoyé avec cet identifiant. Si le
message est reçu 2 fois par le destinataire, c'est au destinataire de
le refuser s'il a déjà traité le premier. ») — **et le socle marque
son état** (D1421, D1423) : en attente, envoyé, acquitté, en erreur
avec le motif, abandonné après les reprises ; **et garde une
trace de tous les envois** (D1422) — chaque message, son identifiant,
sa date, son état, ses tentatives ; la rétention au nettoyage (D1073),
à régler au guide d'exploitation ; **la reprise** —
`retry:`, `timeout:`, la position de sécurité (D625), le doublon
possible et l'idempotence au destinataire (D87) ; **le filtre** — une
émission paraît si l'opération ou la notification qui l'émet est
visible du compte (D1394), le connecteur par son nom, sa famille, ses
`countries:` (D1345) ; **dans la console** — l'exemple du message tel
qu'il partira, sans bouton, c'est l'application qui émet ; à
l'instance, le dernier envoi de chaque émission — le message stocké,
son identifiant, sa date, son état (D1157, D1421) —, que chacun voit pour les
envois que ses appels ont déclenchés ; l'historique entier à l'instance,
pour l'administrateur et la supervision (§23). **L'édition machine des
échanges** (D1423) : le gabarit en fichier, CSV, Excel ou ODS ; le
contrat des webhooks entrants et sortants dans le format standard de
description d'API, avec le reste du contrat ; la forme au domaine 7
(D1025, D1165). **Ce qui s'écrit** : rien de nouveau — la `description:`
de l'entrée du webhook et de l'opération, le `placeholder:` pour
l'exemple ; la complétude (§20) relève une entrée sans description.

## 28. Le D.A.T. — l'architecture technique *(le rang 6 — acquis, D1426–D1435 : le schéma des connexions, les environnements, le paramétrage externe, le dimensionnement et les dépendances ; la déclinaison sur l'entrepôt, D1434)*

**La quatrième documentation** (D1134) : « une description des
inter-connexions entre l'application et son environnement + l'ensemble
du paramétrage externe à l'application mais indispensable à son
fonctionnement » ; le guide d'exploitation (§17) explique
l'installation, la configuration, la supervision et la maintenance. Ses
lecteurs : l'administrateur, le concepteur, l'hébergeur sans les
secrets (§3, D1154). Portée par l'application comme le reste (D1348).

### 1. Le schéma des connexions (D1426, D1433)

**Un diagramme calculé**, comme le modèle de données (D1119), **par
environnement** : au centre l'instance ; autour, un nœud par connecteur
déclaré à l'environnement (D342, D616), groupé par famille — le storage,
les bases d'origine de la reprise, l'authentification, le SMTP, les
fichiers, le géocodeur, les webhooks entrants et sortants, le LLM ; un
trait par flux, dans le sens de l'appel, étiqueté par le protocole et
le port que la classe du connecteur implique ; les `${…}` résolues sans
les secrets, qui paraissent par leur nom (D944) ; les `countries:`
(D1345) ; les données personnelles signalées sur le flux qu'un champ
`rgpd:` emprunte (§18) ; le storage renvoie au chapitre 3 du
dictionnaire. **Le connecteur d'une reprise se distingue** (D1433 : « il
peut être temporaire ou désactiver après un certain temps ») — *ma
lecture* : celui qu'une migration nomme en `from:`, dessiné à part avec
la mention « reprise », le rythme déclaré, une fois ou périodique, et, à
l'instance, son état — actif, le dernier passage, désactivé depuis ;
**la nature de la reprise, totale ou mise à jour** (D1446) ; désactivé,
il reste dessiné et grisé ; il disparaît s'il est supprimé de la
configuration (D1446). **Les silhouettes des postes informatiques sont dessinées par le
moteur** (D1426) — les utilisateurs et leur navigateur, les techniciens
et leurs systèmes, l'administrateur et le concepteur avec les
commandes du moteur — avec les flux qui en partent ; **deux ouvertures
vers l'extérieur** quand l'environnement les déclare (D1454) : l'outil
de supervision qui interroge l'API de la santé (D731), le puits des
journaux — Sentry par exemple — que le `logging.yml` nomme. **Le réseau est un
texte écrit, porté par la description de l'environnement** (D1426 :
« La capacité de Syncytium à décrire son environnement se limite à ce
qu'il peut gérer ou à ce qu'il a besoin. Les parefeux, les dns, les
authentifications, ... ne sont pas de la responsabilité de Syncytium
mais des équipes d'intégration et d'administration système et
réseau ») — *ma lecture* : la `description:` de l'environnement prend
un fichier Markdown (D810) : où est l'instance, ce que traversent les
flux, qui tient le pare-feu et le DNS ; le D.A.T. la place sous le
schéma. **Le rendu** : Mermaid, aux contraintes notées (D1278) ; la
forme au domaine 7.

### 2. Les environnements et leur rôle, les flux et les ports (D1427)

**La table des environnements déclarés** : le nom, la nature — le
staging, la production active, la production passive (D339), la sandbox
et sa référence (D907) —, le rôle, la version et le statut servis, beta
sur le staging, production sur la production (D340) ; pour le passif,
l'actif qu'il double ; sous chaque ligne, le texte du réseau porté par
la `description:` de l'environnement (D1426). **Les relations entre
environnements**, calculées : la copie de la production vers le staging
et son mode de synchronisation (D112–D113), l'actif vers le passif
(D114), la référence vers la sandbox (D907) ; un trait par relation sur
le schéma, avec ce qu'elle emporte — les données, `_migration`,
`_assistance` (D1080,
D1387). **Les flux et les ports**, par environnement et par
connecteur : le protocole et le port de la classe, le sens, ce qui
circule ; pour l'instance, l'adresse et le port qu'elle sert en HTTPS
(D919), les routes de l'API et des webhooks ; une table que l'équipe
réseau lit pour ouvrir ce qu'il faut, sans que Syncytium décide des
règles (D1426). **L'adresse et le port de l'instance entrent dans la
configuration par des variables d'environnement** (D1427 : « le
listen:url + port est à mettre à la configuration mais via des
variables d'environnement (.env). En fait, cela relève du déploiement
et cela n'est pas porté par Syncytium et il ne doit pas être nécessaire
de changer de version si une configuration réseau change. ») — *ma
lecture* : `listen: { url: ${SYNCYTIUM_URL}, port: ${SYNCYTIUM_PORT} }`
dans `environments/<env>.yml`, en proposition, les valeurs dans le
`.env`, hors des versions (D325, D342) ; le D.A.T. les montre résolues.
**Les journaux** : le niveau par environnement (D343), l'emplacement, le
puits, sans valeur confidentielle ; la lecture au guide d'exploitation.
**Ce qui s'écrit** : la `description:` de l'environnement ; un
environnement sans description est relevé par la complétude (§20).

### 3. Le paramétrage externe indispensable (D1428–D1429)

**Ce qui est stable : la liste des variables d'environnement que la
configuration porte** (D1428 : « Ici, je nomme .env en raison de mon
habitude de l'utilisation de Python. Ce fichier pourrait être
différent. Ce qui est stable est la liste des variables d'environnement
portées par la configuration du projet qui est à exposer dans le DAT
(dans la limite des confidentialités) ») — **calculée**, par
environnement : chaque `${…}` référencée (D321), sa source — le fichier
des variables, un mot-clé, un item de la configuration —, son défaut,
sa nature, confidentielle par la marque `*` (D944), où elle est
employée, le connecteur et le paramètre ; à l'instance, si elle est
renseignée, jamais sa valeur quand elle est confidentielle. Le fichier
qui les tient relève du déploiement, non de Syncytium (D1427) ; **il
est créé automatiquement par `syncytium init`**, toutes les variables
référencées, nommées exactement, les valeurs à renseigner — « Pas de
gabarit template (risque d'oubli ou d'erreurs de nom de variable) »
(D1429) ; **toutes les variables sont présentes par construction dans
la configuration** (D1440 : « les éléments de configuration nécessaires
au fonctionnement doivent être présents dans le fichier de configuration
et nulle part ailleurs » — la règle du core et de tout hook) : le
fichier créé à l'amorçage est complet, les confidentielles se
reconnaissent à la marque `*` (D944) et le wizard les chiffre (D902) ;
une version qui ajoute une variable l'ajoute à la configuration, le
fichier se complète. **Les
comptes chez les tiers**, calculés depuis les connecteurs — ce que
chacun attend : un compte du fournisseur d'identité avec son `tenant`,
son `client_id` et son secret, un compte SMTP, un accès à la base
d'origine, une clé du LLM — et complétés à l'écrit : qui le détient,
comment on le renouvelle, dans le texte de l'environnement (D1426).
**Les secrets** : chiffrés par le wizard, le clair refusé au démarrage
avec la commande à exécuter (D902). **Les certificats** : HTTPS partout
(D919) ; par environnement, le certificat employé, son émetteur, son
échéance, écrits ; l'auto-signé de Syncytium signalé comme tel. **Le
DNS et le pare-feu** : écrits dans le texte de l'environnement
(D1426) ; la table des flux et des ports du chapitre 2 en est la base.
**La complétude** (§20) : une variable référencée sans valeur à
l'instance, un environnement sans description ; les comptes et les
certificats, écrits, ne sont pas mesurés.

### 4. Le dimensionnement et les dépendances (D1430–D1431)

**Le dimensionnement de référence**, écrit par Syncytium une fois pour
son core : ce pour quoi le moteur est conçu — la TPE, une vingtaine
d'utilisateurs simultanés, des bases jusqu'à plusieurs Go, un
mono-serveur (D15, D16) — et ce que cela implique de machine, de
mémoire, de disque, de réseau, par classe de storage ; les chiffres au
domaine 7. **Le dimensionnement de l'instance**, calculé : les volumes
par entité et la taille de la base (D1155, D1265), les comptes et les
groupes, les fichiers des entités et leur poids, le rythme des tâches
périodiques et de la reprise ; à côté, la référence, pour que
l'administrateur voie la marge ; au dépôt, le cadre vide (D1157). **Les
dépendances**, calculées : le core, Syncytium-1.0, et sa date (D1361) ;
les dépendances du moteur avec leurs versions épinglées et leur licence
(D924, D19) ; les classes de connecteurs de l'environnement et ce
qu'elles exigent — le pilote de la base, le client SMTP ; **et les
dépendances des hooks du concepteur, déclarées par leur fiche** (D1430 :
« oui, cela doit y figurer. Le projet vient en complément de ce que le
core fournit déjà. ») — **`dependencies:` sur la fiche du hook**
(D1432) : le nom, la version, la licence de chaque bibliothèque
embarquée ; absente, aucune ; reprise par l'inventaire (D1406) et
comparée par la veille (D1431). **La veille et la mise à
jour**, écrites et courtes : la veille des vulnérabilités est hors du
moteur, au dépôt public ou par une action extérieure (D924) ; la mise à
jour du core est une migration technique sur sollicitation (D17),
détaillée au guide d'exploitation. **La veille des CVE — la voie b,
acquise** (D1431 : « je valide la voie b ») : la veille se fait **au
dépôt du source**, par son outillage, et le projet publie **par core un
fichier d'avis de sécurité signé** — l'avis de sécurité, sa gravité, le core qui corrige ;
**l'instance le lit sur autorisation de l'administrateur**, désactivée
par défaut — **le bloc `security_advisories:` de l'environnement**
(D1444) : `url:` l'adresse du fichier par une variable du déploiement,
`every:` le rythme, `1d` par défaut ; absent, « la veille n'est pas
reliée » ; le module d'administration montre le fichier et laisse
l'administrateur lancer la lecture hors de la fréquence (D1445) —,
vérifie la signature, compare à son core et aux
bibliothèques déclarées par ses hooks, et montre ce qui la concerne
ici et à la maintenance (§23), avec une notification à
l'administrateur ; **hors connexion**, le D.A.T. dit « la veille n'est
pas reliée » et l'administrateur dépose le fichier à la main ; la mise
à jour reste la migration technique sur sollicitation (D17) ; **la
nomenclature logicielle** du core et des hooks, CycloneDX ou SPDX, en
édition machine, pour le scanner de l'entreprise ; la lecture du
fichier dit au projet qu'une instance existe et quel core elle fait
tourner — « ça peut s'avérer intéressant pour moi concernant le fait
que Syncytium soit utilisé et quelle version », l'auteur l'assume,
« même si rien empêche un tiers de dupliquer le dépôt et de travailler
avec sa version » ; la forme du fichier, de la signature et de la
nomenclature au domaine 7. **Les postes informatiques des utilisateurs** : les navigateurs
supportés et leur version minimale, écrits par Syncytium pour son
core ; rien d'autre n'est requis. **La complétude** ne mesure rien ici.

*La déclinaison sur l'entrepôt est faite (D1434) ; la colonne 4 de la
matrice est écrite dans les onze artefacts et la matrice d'ensemble ;
le rang 6 est clos (D1435).*

## 29. Les points ouverts *(rafraîchis à la clôture du rang 9, le 25/10/2026)*

*Tranchés et retirés de la liste : les lecteurs (§3, D1139–D1154), le
plan de la fonctionnelle (§6, D1189), les masques (§7, D1190–D1193),
les formats et la commande (§11, D1165–D1168), `documentation.yml`
(§12, D1164), la méthode (§13, D1158–D1159), la documentation du socle
dans celle de l'application (D645 → le chapitre 2 de §6, D1189), les
modes opératoires comme chapitre (§24 → §22, D1188), le parcours guidé
comme chapitre (§19 → §22, D1187) ; le guide d'exploitation (§17, le
rang 7, D1447–D1477) ; la langue apportée par un projet, un hook de
langue, et la même règle des langues partout (D1465–D1475) ; la
maintenance, les risques et les améliorations (§23, le rang 8,
D1478–D1496) ; la complétude et son inventaire (§20, D1478–D1488) ; la
promotionnelle (§30, le rang 9, D1497–D1514) — née, à deux niveaux.*

1. *(clos le 11/10 — D1171, D1184, D1186 confirmés, D1197–D1199)* ;
2. *(clos le 11/10 — le rang 1 entier, D1238 : les sept sections, les
   déclinaisons, les neuf rubriques, le menu)* ;
3. *(clos le 11/10 — avec le rang 1, D1238)* ;
   les compléments (« mes droits », les notifications, les documents
   produits, la recherche) ; la colonne 1 de la matrice dans les
   artefacts ; les déclinaisons sur le véhicule, la banque, l'entrepôt ;
4. *(clos le 11/10 — l'inventaire des défauts du socle écrit dans
   configuration.md, à trois niveaux, D1239)* ;
5. *(clos le 13/10 — le plan du dictionnaire de la donnée, §4,
   D1241–D1265)* ;
6. *(clos le 14/10 — §5 acquis, D1266–D1278 ; la forme au domaine 7,
   avec les contraintes Mermaid notées : le préfixe des paquetages, les
   styles et les compartiments non rendus)* ;
7. *(clos le 14/10 — §8 acquis, D1287–D1290 ; le seuil par la courbe de
   Pareto, 80/20)* ;
8. *(clos le 14/10 — §9 acquis, D1281–D1283)* ;
9. *(clos le 24/10 — le rang 5 entier, D1393–D1425 : la console
   interactive aux droits du compte, les écarts filtrés, la forme au
   domaine 7)* ;
10. les pièces encore en proposition, à arbitrer à leur rang : — le
    guide d'exploitation (§17) acquis au rang 7 (D1447–D1477) ; §18, la
    conformité, acquise au rang 3 (D1317–D1344) ; la complétude et son
    seuil (§20) acquis au rang 8 (D1478–D1488) ; la maintenance (§23)
    acquise au rang 8 (D1489–D1496) — restent les seuils de la
    télémétrie, à leur calibration ; l'assistance (§25) acquise au rang 4
    — fondue dans §26, chapitre 3 (D1363–D1374) ;
11. le contexte (D1131, D1133–D1135) : la formation comme usage ; la
    réglementation élargie à la sécurité ; les compléments par
    documentation ;
13. *(ouvert le 15/10 — hors rang)* les colonnes du socle au stockage —
    l'identité technique, le soft delete, l'audit — à étudier à
    l'implémentation (D1305) ;
12. *(clos le 11/10 — l'IA, D1222–D1226 : elle assiste le concepteur par
    une skill de la documentation du développeur, le moteur génère sans
    elle ; la skill s'écrit au rang 5.)*

## 30. La promotionnelle *(le rang 9 — acquis, D1497–D1514 : deux niveaux, la plaquette de l'application, la démonstration, l'argumentaire du socle ; `promotional:` au projet)*

**« une documentation promotionnelle pour exposer et vendre une
application »** (l'auteur, D1131) — la sixième documentation, **la seule
à faire naître** (le contexte, 6) : ses lecteurs sont le prospect et le
dirigeant (§3, D1152), **le mode public** (D1150, `visibility:` — D1151)
la diffuse sans aucun droit — rien de confidentiel, aucune donnée. Trois
matières (le plan, le rang 9) : **la plaquette** — la structure générée
et les textes écrits —, **la démonstration** — l'instance d'essai et son
jeu de données (D869) —, **l'argumentaire du socle** — l'open source
(D19), une instance par client, les API, l'auto-documentation, la part
de Syncytium ; et **le module de présentation de l'outil**, servi par
l'instance de Syncytium seul, qui est son propre site vitrine
(D1447–D1448).

**Deux niveaux** (D1497 : « il existe 2 niveaux de promotionnelle ») :
**celle de Syncytium** — « les avantages, sa facilité d'utilisation et
les inconvénients => Expliquer et démontrer le choix de la plateforme et
l'ouverture vers d'autres usages » — le module de présentation de
l'outil (D1447), servi par Syncytium seul, la matière de l'étape 3 ; ses
lecteurs, qui choisit la plateforme ; **celle de l'application** — « pour
faire adhérer la direction, les managers et les collaborateurs à
l'application et à son usage » — la plaquette et la démonstration, les
étapes 1 et 2 ; ses lecteurs d'abord à l'intérieur, par persona ; le
mode public (D1150) reste sa déclinaison vers l'extérieur, le prospect
et le partenaire, sans aucun droit.

### 1. La plaquette de l'application (D1497–D1498 — acquis)

1. **Son but et ses lecteurs** : l'adhésion — elle s'adresse d'abord à
   l'intérieur, la direction, les responsables métier, les
   collaborateurs, et dit ce que l'application change pour chacun ; elle
   se lit avec un compte, à tout degré, `reader` compris, et c'est **la
   première page de la documentation dans l'application** ; le mode
   public (D1150) reste sa déclinaison vers l'extérieur, le prospect et
   le partenaire, sans aucun droit et sans donnée.
2. **La structure générée**, dans l'ordre d'une plaquette : **le
   projet** — le nom, la description, le concepteur, le contact, les
   droits d'auteur (D1153, D1355), les langues ; **les modules** — leur
   `title:` et leur `description:` (D1120), ce que chacun permet ; **le
   modèle d'ensemble en image** — le diagramme de §5 réduit aux entités
   et à leurs liens, les titres sans les champs ; **« pour vous »** — par
   persona (§22, D1200), ce que l'application change pour son groupe,
   ses scénarios comme cas d'usage, les écrans de ses scénarios rendus
   par Syncytium lui-même (D1129), peuplés des `placeholder:` et jamais
   de données ; **« quoi de neuf »** — les notes de la version en
   production la plus élevée (D1112, D1123).
3. **Les textes écrits** : le ton et la promesse sont au concepteur
   (D1122) ; le texte vient de **`pages: presentation:`** du
   `documentation.yml` de la version (§12), par langue selon la règle
   des langues (D1474) — le besoin, ce que l'application change, ce qui
   ne change pas ; **un texte par persona, facultatif**, dans la fiche du
   persona ; Syncytium n'invente aucune promesse — sans texte, la
   plaquette montre la structure seule et la complétude (§20) relève le
   manque. **Le plan** (D1499 : « ajoute une section promotional: qui
   permet de structurer la documentation promotionnelle si le
   concepteur souhaite proposer un plan et une succesion d'écrans ») :
   `pages: promotional:`, une liste ordonnée — un texte, un écran, un
   persona et ses scénarios —, qui remplace la structure par défaut
   quand elle est écrite ; **une vue mise en promotionnelle** dit qu'elle
   peut faire partie de la promotion, « mais ne dit pas son ordre, ni
   la composition » — elle entre dans la structure par défaut sous le
   persona de son groupe, le plan dit le reste ; un plan qui cite une
   vue non marquée est une erreur d'ingestion (D1500). **La marque dans
   l'application** (D1501 : « Une vue marquée comme promotionnelle peut
   être identifiée par une marque sur la vue dans l'application
   elle-même … cela fait partie des points clés du projet pour son
   adhésion ») : un signe du socle sur la surface — un pictogramme et
   son texte du catalogue (D1160), « un point clé du projet » —, qui
   ouvre la plaquette à l'item de cette vue ; il ne se configure pas, la
   marque `promotional: true` suffit.
4. **`visibility:` tranchée** (D1151 attendait ce rang) : `promotional`,
   le défaut — la plaquette seule, sans compte ; `public` — la plaquette
   et toute la documentation en mode public, sans donnée ni rien de
   confidentiel ; `private` — rien sans compte. Dedans, la plaquette se
   lit toujours. **Sans promotionnelle** (D1511 : « Une clé de la
   configuration pourrait indiquer que l'application ne dispose pas de
   promotions et qu'elle n'en aura pas ») — la clé validée (D1513) :
   `promotional: false` au projet, le défaut `true` ; à `false`, la
   documentation 6 n'existe pas — ni générée, ni servie, ni au dépôt,
   ni en mode public, où seule la page d'accueil reste (D1156) — ; la
   complétude (§20) ne compte plus le texte de présentation ni le plan,
   le persona restant à la fonctionnelle (§22) ; un plan ou une vue
   marquée avec `promotional: false` est **une alerte d'ingestion, non
   une erreur** (D1512 : « cette option peut être utilisée
   temporairement ») — le plan et les marques dorment, la clé se pose
   et se retire sans toucher au reste ; et `visibility: promotional`,
   écrite ou par défaut, **passe à `private`** avec une alerte (D1528 :
   « mettre une alerte pour indiquer que la visbillité est passée à
   privée »).
5. **Trois canaux**, le même contenu : dans l'application, à tout
   degré ; en édition imprimable, la plaquette en PDF par un gabarit
   (D1143) — la réunion de direction, le papier sur le bureau ; au dépôt,
   `syncytium document <env> promotional` (D1167) ; le mode public en est
   l'extrait sans compte.

### 2. La démonstration (D1503–D1505 — acquis)

1. **L'instance d'essai est une sandbox** (D907–D912) **dont tous les
   connecteurs sont mockés et dont le storage est remplacé par un
   sqlite** (D1503) : elle ne duplique aucun environnement de référence,
   elle part du jeu de données ; les connecteurs mockés rendent ce que
   le concepteur leur fait rendre (D627), aucun service réel n'est
   touché ; le sqlite rend l'instance portable — l'application qui
   démarre seule (D729) ; **ou un storage de classe `memory`** (D1045 ;
   D1507–D1508 : « un storage … qui ne fonctionne qu'en mémoire avec un
   ratio d'espace … n'occupe aucune place sur le disque et se supprime
   facilement » — « utilise "memory" ») — rien à nettoyer, l'arrêt
   efface tout.
2. **Le jeu de données** (D1504 : « porté par un jeu de fichiers CSV dont
   les noms de fichiers sont liés à la clé "dataset:" (clé facultative)
   … un fichier CSV par entité. Ces fichiers peuvent être issus de
   données inventées, réelles ou générées par l'IA. Cela est de la
   responsabilité du concepteur et des outils qu'il utilise ») :
   `dataset:` sur l'environnement sandbox de démonstration (la forme,
   D1537 : une carte, chaque entité vers son fichier CSV) ; les
   fichiers dans le gabarit de l'import (D1211, D1412), chargés par son
   dry-run tout-ou-rien (D234) à l'initialisation et à la recharge ; des
   données réelles engagent le concepteur — le RGPD, la confidentialité
   du dépôt ; sans `dataset:`, la démonstration part vide. Pour la
   démonstration d'une application rétro-conçue, les données se
   génèrent par une extraction partielle des données d'origine, ou par
   une création ; la rétro-conception est alors un argument pour
   l'adhésion — une application proposée sur la base d'un modèle de
   données que les utilisateurs connaissent peut-être déjà (D2102).
3. **Le parcours** : « Le parcours écrit via les personas reflète la
   démonstration » (D1505) — les scénarios des personas (§22) sont le
   script ; un compte de démonstration par persona, dans son groupe,
   créé à l'initialisation de la sandbox, les mots de passe dans le
   fichier des variables (D1429), aucun utilisateur réel ; les planches
   (D1129) sont le guide papier de celui qui démontre ; la complétude
   (§20) relève un scénario que le jeu de données ne nourrit pas.
4. **La remise à zéro** : la recharge de la sandbox (D922) ramène la
   démonstration à son jeu de données — un geste d'administration
   (D921), avant chaque séance ou chaque nuit par une opération
   périodique.
5. **Où elle paraît** : à l'instance seulement ; au dépôt, la plaquette
   dit qu'une démonstration existe et renvoie au contact (D1153) ;
   dedans, la plaquette y mène par un lien quand la sandbox de
   démonstration est déclarée ; le mode public n'y mène pas, la
   démonstration demande un compte.

### 3. L'argumentaire du socle — la promotionnelle de Syncytium (D1506–D1509 — acquis)

1. **Ce qu'elle est et qui la lit** : la plaquette de Syncytium
   lui-même, le second niveau de D1497, construite par le même
   mécanisme que celle d'une application (D1498–D1501) sur l'instance
   de Syncytium seul, qui est son propre site vitrine (D1448), en mode
   public ; ses lecteurs, ceux qui choisissent la plateforme — le
   décideur, le concepteur, le prestataire ; portée par le dépôt de
   Syncytium (D1348), comme toute documentation de Syncytium lui-même.
2. **Le module de présentation de l'outil** (D1447) porte le plan
   `pages: promotional:` de cette plaquette — des textes écrits par
   l'auteur, par langue du core, et des écrans de Syncytium marqués
   promotionnels : la documentation servie, le tableau de bord de la
   santé, l'assistance, la console d'API. **Sa démonstration** (D1506 :
   « à partir d'une phrase ou d'un besoin assez simple, Syncytium génère
   un fichier de configuration unique, puis le charge et montre le bon
   fonctionnement de l'application avec un seul connecteur "le storage"
   … Passé la démo, la base se supprime ») : sur le site vitrine, une
   page « essayer » — le visiteur écrit son besoin ; l'IA, armée de la
   skill du core (D1224–D1226) **par un connecteur `llm`** (D1510, D957 —
   le seul connecteur réel de la démonstration, tout échange tracé, aucune
   donnée de l'instance), écrit un `syncytium.yml` unique dans la
   forme du tiny (D1114) — c'est l'IA qui écrit la configuration, le
   moteur génère sans elle ; Syncytium l'ingère en sandbox de
   démonstration (D1503) sur **un storage de classe `memory`** (D1045,
   D1507–D1508 — en mémoire seule, avec un ratio d'espace, rien sur le
   disque, la base se supprime à la fin) ; un compte de démonstration
   éphémère, aucun autre connecteur, aucun mail ; **la configuration
   générée est montrée au visiteur à côté de l'application** — c'est
   l'argument lui-même, la configuration est l'application. Les cas
   d'usage du dépôt sont des exemples, qui porteront potentiellement
   une application (D1506) ; ils ne sont pas la démonstration.
3. **La matière**, quatre parties écrites : **le choix de la
   plateforme** — la configuration est l'application, la documentation
   en est la partie visible (D1137) ; une instance par client, le dépôt
   du client distinct (D336) ; les API sous contrat par version (§10) ;
   l'open source AGPL, le moteur retourne au commun (D19) ; **la
   facilité** — `syncytium init` en une ligne (D1447), des petits
   fichiers YAML, la skill qui arme l'IA du concepteur (D1224–D1226), la
   complétude qui dit ce qui manque (§20) ; **les inconvénients, dits**
   (D1497 : « les avantages, sa facilité d'utilisation et les
   inconvénients ») — la discipline, tout dans la configuration et rien
   à côté (D1440), toutes les langues ou l'erreur (D1474), un moteur qui
   pose ses contraintes (D1439) ; le périmètre, la TPE, une à trois
   langues (D217) ; la jeunesse du projet et sa dépendance à son
   auteur ; **l'ouverture vers d'autres usages** — les huit cas, les sept
   familles de hooks (D52, D1467), les familles de connecteurs.
4. **Ce que Syncytium génère de lui-même** : l'inventaire du core — les
   familles de hooks, les types du catalogue, les connecteurs, les
   commandes, les neuf documentations — ; les plaquettes des cas comme
   exemples ; le « quoi de neuf » du core, ses notes de version. Les
   textes de l'argumentaire, les inconvénients compris, sont écrits par
   l'auteur, jamais générés.
5. **Trois canaux** : le site vitrine, en mode public ; le dépôt de
   Syncytium, `docs/` consultable sur GitHub — le rang 10 (D1316) ; le
   PDF par gabarit (D1143).

*(L'entrepôt déclare `promotional: false` — sa déclinaison n'a plus
d'intérêt ; la colonne 6 de la matrice est écrite dans les onze
artefacts et la matrice d'ensemble, validée ; le rang 9 est clos,
D1514.)*
