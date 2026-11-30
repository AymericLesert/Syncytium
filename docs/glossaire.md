# Glossaire

Cette section décrit les mots clés utilisés dans le projet Syncytium. Nous distinguons dans le projet les termes français utilisés pour la communication et les termes anglais (universels) pour la configuration et la traduction technique des concepts abordés.

---

**Abréviation** (`abbreviation:`) — La forme abrégée du libellé d'un
champ, par langue, pour la tablette et le smartphone, et partout où la
place manque, comme la colonne étroite d'une liste. Sans elle, le
libellé. *Ex. : `abbreviation: { fr: Ouv., en: Opened }`.*
*(D265, D1619, D1622)*

**Action** — Une étape d'une opération : l'exécution du hook, une
notification, une édition, une mise à jour, un webhook sortant, ou une
autre opération. Une opération se déclare comme une suite d'actions.
*(D1745, D1750)*

**Acte** — Le composant qui déclenche une opération : le bouton, l'icône,
le passage d'étape d'un wizard. L'utilisateur acte, Syncytium exécute.
*(D432, D444, D456)*

**Administration** — Les actes qui règlent une application en service
sans toucher à sa description : les comptes, les affectations, les
réglages, la supervision. Ils vivent en base, se font dans le module
d'administration, au degré `administrator`, et laissent tous une trace.
*(D341, D699, D710)*

**Agrégat** — Un enregistrement « racine » et tout ce qu'il possède,
pris comme un tout indivisible. Une commande et ses lignes s'enregistrent,
s'historisent et disparaissent ensemble. À ne pas confondre avec la fonction
d'agrégation, `sum` ou `count`. *(D101, D1564)*

**Alias d'une entité source** (`alias:`) — Le nom donné à une entité qui
décrit une table de la source avec son propre filtre : plusieurs entités
peuvent ainsi lire la même table. `alias:` porte le nom de l'entité,
`name:` celui de la table ; l'identifiant de l'entité est son alias s'il
est défini, sinon son nom. C'est un nom exploitable, à la suite d'un
filtre appliqué sur l'élément principal ; `alias:` couvre le même
concept sur un connecteur, le nom stable. *(D966, D1918, D2141)*

**Amorçage** — Le premier accès à une application qui n'a encore aucun
administrateur : le compte de secours l'ouvre, tant qu'aucun compte
administrateur n'existe. *(D33, D2163)*

**Anonymisation** — L'effacement des données personnelles d'un
enregistrement, qui garde son squelette : les liens tiennent, le
contenu s'efface, la fiche et son historique ensemble ; la valeur de
remplacement est construite au hasard, jamais dérivée de l'origine.
*(D139, D696, D1812)*

**Arrêt brutal** — L'arrêt que personne n'a demandé : le serveur tombe
en panne, son alimentation est coupée, le système interrompt le
processus du moteur. Le redémarrage qui le suit le signale à
l'administrateur, et vérifie ce qu'il a surpris : une tâche en cours,
une transaction interrompue. Ce qui était en construction est supprimé,
puis refait en entier : la base miroir d'un passage, la nouvelle
instance d'une migration de version, le dossier interne d'une version
en cours d'ingestion. *(D2134, D2154)*

**Arrêt de l'application** — Le temps du moteur qui met l'application en
position de sécurité, pour assurer un bon redémarrage : la page de
maintenance, les déclenchements suspendus, le passage en cours
interrompu, les connecteurs relâchés. C'est l'arrêt demandé ; l'autre
est l'arrêt brutal, après lequel Syncytium garde une position de repli.
*(D621, D2134, D2135, D2154)*

**Assistance** (`_assistance`, module interne) — La
F.A.Q. vivante du socle : l'utilisateur pose une question depuis un
écran, le concepteur ou un responsable métier répond ; la question
répondue nourrit la F.A.Q. générée, le chat et la complétude. Chaque
surface nomme, dans `assistance:`, les groupes qui traitent une
anomalie, répondent à une question, enregistrent une évolution.
*(D1132, D1363–D1374)*

**Association** (`association with`) — Le lien souple entre
enregistrements, sans possession : chacun vit sa vie.
*Ex. : `tags: association with catalog.tag`.* *(D400)*

**Audit des lectures** (`trace:`) — L'enregistrement de qui a lu quoi,
quand et par où — l'écran, l'export, l'impression, l'API, le connecteur
—, dans un stockage distinct de l'historisation, une entité du module
d'administration. `trace:` se règle en cascade, des settings au champ, le plus proche
l'emportant : `sensitive`, le défaut du socle, les champs sensibles seuls ;
`audit`, tout ce qu'il marque ; `limited`, exclu de toute trace. Sur une
entité auditée, toute action est tracée. La ligne porte l'identifiant de
l'enregistrement et, pour un champ, son nom, jamais sa valeur, que
l'historique donne à la date ; une ligne par enregistrement lu, un
stockage « intelligent » à envisager pour le volume. Les actes
privilégiés s'y tracent aussi, avec leur motif. *(D702–D704, D1814,
D1815, D1817)*

**Audience** — Le public d'une donnée : l'interne, les collaborateurs,
par leurs groupes ; l'externe, les clients, par l'appartenance de la
ligne — directe, indirecte, ouverte ou non exposée, le défaut —, fermée
par défaut. *(D70, D71)*

**Bascule** — Dans une migration, le moment où ce qui a été préparé à
part devient l'existant : dans une reprise, les différences de la base
miroir sont reportées dans la base de l'application, en une
transaction ; dans une migration de version, Syncytium change de
référence, vers la version cible — une version est un couple de deux
pointeurs, vers l'instance de la base de données et vers la version
ingérée : la bascule est rapide, et la version
antérieure est conservée le temps de sa rétention. Elle s'applique en
entier, ou pas du tout. *(D9, D1041, D1974, D2136, D2138)*

**Base miroir** (`mirror:`) — La base, à l'image de la destination,
où une reprise de données se construit et se contrôle avant d'être
reportée dans la base de l'application ; elle vit le temps de la
migration. Elle ne se déclare pas dans un processus de migration : elle
sert leur enchaînement, et se déclare dans le fichier de l'environnement,
par `mirror:`. Le bloc porte `storage:`, son connecteur — par défaut
`memory`, la classe en mémoire de la famille `storage` ; il se configure
pour une base très volumineuse —, et `retention:`, la durée pendant
laquelle le détail des passages se garde — par défaut quatre-vingt-dix
jours, le nettoyage à chaque début de journée. La forme courte nomme le
connecteur, et la rétention entre crochets : `mirror: temporaire`,
`mirror: temporaire[5d]`. *(D1044, D1045, D1889–D1892, D1894)*

**Boîte de dialogue** — Une fenêtre que l'application dessine dans sa page,
au-dessus de la surface : un message, puis confirmer ou annuler. C'est une
fenêtre assumée. La fenêtre surgissante du navigateur, la popup, ne sert
jamais. *(D601, D1605)*

**Bris de glace** — L'activation du compte de secours quand
l'authentification est indisponible ; indépendant de tout connecteur
externe, toujours audité et alerté. Il vient d'abord quand l'annuaire
ou le SSO ne répond plus : le mode safe ne sert que s'il ne suffit pas.
*(D81, D2163, D2192)*

**Cache d'une migration** (`cache`) — Le mécanisme qui garde des valeurs
le temps d'un passage. Il n'y en a qu'un, et deux façons de l'utiliser :
le moteur s'en sert lui-même, pour la lecture d'une autre entité par un
calculé ; le concepteur y déclare une entrée dans une règle, par
`cache.push`, relue par `cache.pop`. L'entrée se déclare à son premier
`push`, sans déclaration explicite. *(D822, D965, D1920, D1923, D1925)*

**Carrousel** (`viewer[carousel]`) — La succession des images d'une
collection, qui défile à intervalle régulier ou à la touche.
*(D475, D476)*

**Cartouche** — L'en-tête ou le pied obligatoire d'une édition : le
numéro de version, la date, l'auteur de l'édition. *(D1142)*

**Cascade** — Le chemin de lecture des réglages : la version, puis le module,
puis l'entité, puis le champ ; le plus proche l'emporte. Voir Réglage.
*(D359/D360, D1174)*

**Catalogue (des textes du moteur)** — Les libellés, intitulés et
gabarits génériques de Syncytium, codifiés et uniques, un catalogue par
langue portée ; en couches — le moteur, le hook, l'application — le
plus proche l'emporte ; une langue attendue qui manque est une erreur
d'ingestion. Une langue que le core ne porte pas est apportée par le
projet : `syncytium language <référence> <souhaitée>` construit le
catalogue, le concepteur le traduit item par item. *(D1160–D1163,
D1465)*

**Champ** (`field`, le bloc `fields:`) — La plus petite donnée d'une
entité. Elle se caractérise par : un nom, un type, des propriétés.
*Ex. : `company_name: text[80]` — la raison sociale, 80 caractères au
plus.* *(D118)*

**Champ calculé** (`computed`) — Un champ dont la valeur est déduite par une opération. Par nature, cette information n'est pas modifiable par un utilisateur. Elle se rafraîchit en fonction des évolutions de valeurs de champs dont il dépend.
*Ex. : `total_orders: { computed: count(orders) }`.* *(D90)*

**Champ hors mapping** (`unmapped:`) — Un champ que la cible possède et que
les règles d'une reprise ne touchent pas : il naît à sa valeur par défaut
et garde ensuite sa valeur, la saisie restant libre. Une règle qui
l'alimente est une erreur d'ingestion. C'est une volonté déclarée, non un
oubli. La propriété s'appelait `unchanged:`. *(D941, D1965)*

**Chat** (`chat`, le module du socle) — L'écran où l'utilisateur
interroge en langue naturelle la somme des connaissances de l'instance
— les données et leur description — par un modèle de langage déclaré
en connecteur (`llm`). Le chat ne sait que ce que l'utilisateur peut
consulter ; il répond et fournit les données, la mise à jour passe par
les interfaces de l'application ; les données personnelles sont
anonymisées avant tout envoi, hors celles qui lui reviennent ; chaque
question et chaque réponse sont tracées dans une **session
d'échanges**, adossée à un module — une session par module et par
utilisateur. *(D957–D959)*

**Classeur** — Un fichier de feuilles de calcul lu comme une source de
format : Excel, par la classe `xlsx`, et derrière lui les formats libres
d'OpenOffice et les feuilles en ligne comme Google Sheets. La carte
`entities:` du connecteur dit sa lecture : la plage, `range:`, ou la
feuille-formulaire, `single:`, et ses colonnes, `fields:`, chacune avec
son type et sa cellule, `reference:`, ou son entête, `label:`.
*(D846–D848, D1932, D1933, D1936)*

**Classe de connecteur** (`class`) — L'implémentation d'une famille :
`postgresql`, `ban`, `smtp_std`… Elle remplit le contrat de sa famille,
expose ses paramètres, le nom, le type, le défaut, la marque du secret,
et peut compter des propriétés propres. Le socle en fournit, un hook de
connecteur en ajoute. *(D613, D1711, D1713, D1714)*

**Clé fonctionnelle** (`identity`) — Identifie un enregistrement
aux yeux du métier de façon unique : un code client, un numéro de facture. Elle peut
changer un jour ; l'identité technique, elle, jamais. Toute entité
en porte au moins une, la sienne ou celle qu'elle hérite de sa racine ;
ses champs sont obligatoires par définition. Une entité peut en porter
plusieurs, nommées (`identities:`) : la première est l'identité de
naissance, obligatoire ; les suivantes sont acquises — un numéro
attribué à la validation — et ne valent qu'une fois complètes.
*Ex. : `identity: code` ; `identities: { mensuelle: [client, mois],
numero: [numero] }`.* *(D142/D357, D1035/D1039, D1170–D1171)*

**Collection** — Une valeur à plusieurs éléments : une liste, une
composition, une association. Elle porte ses méthodes : `sum`, `count()`,
`first`, `group`, `sort`… *Ex. : `lignes.sum(montant)`.* *(D580, D887,
D1015–D1017)*

**Commande** (`syncytium …`) — Un geste de l'exploitation lancé hors de
l'application, sur la machine de l'instance : l'installation, le
chiffrement d'un secret, la rotation des clés, la copie d'un
environnement, les instances d'une sandbox, l'édition d'une
documentation, la rétro-conception. *(D708, D730, D1080, D1360, D2098)*

**Compétence** (*skill*) — Un savoir-faire écrit pour un assistant
d'IA, tenu dans le projet Syncytium : il lui dit comment mener un
geste, et quoi vérifier. Deux sont annoncées : garantir que toute
classe de storage respecte le contrat ; repérer une valeur laissée en
clair et la faire chiffrer, avant le dépôt. *(D2136, D2154, D2155)*

**Compte** — L'identité sous laquelle une personne ou un programme
entre dans l'application. L'entité système `user` le porte, avec ses
groupes et ses modules ; son identifiant interne est stable, quel que
soit son login ou son adresse. Quatre types : technique, utilisateur
interne, client provisionné, client auto-créé. *(D77, D82, D719)*

**Compte de secours** — Le compte administrateur qui ouvre
l'application quand aucune autre entrée n'est possible. Il n'y en a
qu'un : il sert l'amorçage, le bris de glace et le mode safe. Son mot
de passe vit dans les variables d'environnement, hors de l'annuaire et
hors de la description. *(D33, D81, D718, D2163)*

**Complétude du schéma** — Dans une reprise, la part de la description
d'une source qui tient encore face au modèle lu par le connecteur : les
colonnes décrites encore présentes, au type compatible, rapportées aux
colonnes décrites. Une colonne que la description ne cite pas reste une
anomalie de complétude, rendue au concepteur.
*(D862, D1053, D1056, D1060)*

**Complétude (de la documentation)** — Le rapport du concepteur : ce
qui devrait être écrit et ne l'est pas — les descriptions, les aides,
les libellés d'énumérés, les masques, l'entité sans aucun `rgpd:`. Un
défaut du socle n'est pas un manque, sauf quand il tient lieu d'un
texte pour le lecteur (le `label:` absent) ; elle compte, elle ne
devine pas ; une ligne de commande la mesure avec le moteur de la
génération, le seuil reste à la discrétion du concepteur — Syncytium ne
refuse jamais une version. Elle compte ce qui n'est décrit dans
aucune langue : un texte sans une langue de la version n'est pas un
manque mais une erreur d'ingestion (D1474). L'inventaire consolidé —
dix-neuf manques en quatre familles — est la table de §20. *(documentation.md §20,
D1173/D1177/D1182, D1221, D1474, D1478)*

**Composant graphique** (`component`) — La représentation graphique d'un champ à l'écran ou sur un document (PDF, Excel, ...) : la jauge d'un pourcentage, le calendrier d'une date, le toggle d'un booléen. *(D64)*

**Type composé** — Un type prêt à l'emploi, fourni par Syncytium ou proposé par une extension, bâti sur un type de base
avec sa validation incorporée : `amount` (un montant et sa devise),
`siren` (contrôlé), `period` (début ≤ fin)… *(D122)*

**Composition** (`list of`) — Le lien de possession : le parent déclare
ce qu'il possède, les enfants naissent, vivent et disparaissent avec
lui. *Ex. : `lines: { type: list of order_line }` — la commande possède
ses lignes.* *(D399)*

**Compteur** (`counter`) — Un numéroteur automatique : jamais deux fois
le même numéro, jamais de trou. Il peut être réinitialisé sous condition. Mais, la clé générée depuis le compteur doit être unique.
*Ex. : `number: { type: counter, format: "CMD-{year}-{counter:000000}" }`.*
*(D154/D409)*

**Concepteur** (anciennement *technicien*) — Celui qui écrit la
description. Un rôle, pas un métier : une à plusieurs personnes le
portent. Le concepteur est celui qui porte la validité de la
configuration et la stabilité de l'application. *(D95, D1148)*

**Condition indispensable** — Ce sans quoi l'application ne démarre
pas : pouvoir envoyer un mail à l'administrateur. Le canal d'alerte passe
avant tout ; le mode safe seul en est exempté. Donner la classe `none`
au connecteur `smtp` permet de passer outre : l'application démarre
sans exiger l'envoi. *(D626, D745, D763, D2154)*

**Conditionnel** (`if … else`) — L'expression qui choisit une valeur selon une
condition, la valeur d'abord : `valeur if condition else autre`. Les cas
s'enchaînent de gauche à droite ; un `if` sans `else` vaut nul quand la condition
est fausse. *Ex. : `"cloture" if date_fin is not null else "actif"`.* *(D580, D1109–D1110)*

**Confidentialité** (`confidentiality`) — Le niveau d'exposition d'une
donnée : `public` (partout), `protected` (l'interface et les tâches),
`private` (les tâches seulement) — resserrable par groupes. *(D25)*

**Connecteur** (`environments/<env>/connectors.yml`) — Une passerelle entre
Syncytium et un système tiers : une base de données, un annuaire, des
fichiers, un géocodeur, un serveur de mail… Le connecteur décrit ses
entrants et ses sortants — la lecture et l'écriture selon les
spécificités de sa famille. Il est **global** (aucune déclinaison par
module ni entité) et **déclaré à l'environnement** : chaque
environnement les siens, la complétude vérifiée à l'ingestion. **Son
type est sa famille — et son contrat** : neuf familles, définies par le
socle (`storage`, `smtp`, `file`, `directory`, `location`,
`authentication`, `siren`, `webhook`, `llm`) dont chacune contraint les
méthodes ; sa **classe**
(`postgresql`, `ban`, `smtp_std`…) remplit le contrat. Toute classe
implémente le socle commun : `initialize`/`release`,
`connect`/`disconnect`, `ping()` (le statut, la fréquence à
`every:`), `onerror` (le mock ou la page de maintenance),
`describe()` (la documentation de l'instance). Ses propriétés le
paramètrent (pas de contexte — il naît au démarrage du projet) ; ses
secrets référencent des variables d'environnement (chiffrables) ; le
câblage nomme les rôles : l'environnement désigne le storage du modèle
(`storage: entrepot`), la migration sa base d'origine (`from:`) — le
socle par le nom, le hook par `uses:` (D1710) ; `when:
<connecteur>[.<entrée>]` abonne une opération à ses événements.
L'application ne démarre que si le mail à l'administrateur est
possible — le canal d'alerte avant tout. Le stockage des entités est
lui-même un connecteur — et Syncytium sait convertir ou transférer
d'un connecteur à l'autre. *(D79, D603–D642, D1708–D1716)*

Exemple : `location: { class: ban, parameters: { url: … } }`.

**Constructeur** — La fonction au nom d'un type, qui fabrique une valeur
de ce type à partir de ses parties. *Ex. : `amount(ARCNPMP)`,
`measure(ARCNEPAISS, "mm")`, `datetime(MVCJSAI, MVCTSAI)`.* *(D659)*

**Conteneur** — Un composant qui organise d'autres composants sans
rendre de champ : `sections` et `section`, `tabs` et `tab`, `pages`,
`page`, `header` et `footer`. *(D450, D456, D489)*

**Contexte** (`context`) — L'entité du moteur, en lecture seule :
l'utilisateur, le moment, l'instance, le module, la page d'un document,
les paramètres. *Ex. : `context.now`, `context.user`.* *(D254, D588–D591)*

**Core** — Une version de Syncytium, que nomme la première clé de
`syncytium.yml` : `from: Syncytium-1.0`. Chaque core a son moteur
d'interprétation de la configuration et sa conversion en documentation ;
un core plus récent sait lire les descriptions du précédent. *(D1083,
D1361)*

**Couverture des données** — Dans une reprise, le taux des lignes lues
sans erreur, rapportées aux lignes lues ; ce que `filter:` écarte n'y
entre pas. Ce n'est pas la clé de lecture d'une source, qui s'appelle
`partition:`. *(D663, D862, D1056, D1929)*

**Crochet** (`type[paramètre]`) — La convention d'écriture qui glisse
un paramètre dans un nom : `text[3..10]`, `time[hh:mm]`,
`counter[accounting]`. *(D366)*

**Cycle de vie** (`states: <champ>`) — La suite d'états qu'un
enregistrement traverse : brouillon, confirmée, expédiée… Porté par un
champ énuméré désigné, chaque état déclare ses droits (`allow`) et ses
passages (`promote`/`demote`) — le graphe se lit, le moteur refuse tout
passage hors graphe. *Ex. : `states: status`.* *(D421–D428)*

**Configuration** (`settings`) — Tout ce que le concepteur écrit : l'ensemble des
fichiers YAML qui décrivent l'application. Syncytium la lit, la
vérifie, puis la fait vivre. *(D336)*
La configuration peut se décomposé par étage (la version, le module, l'entité) et diffusés en cascade à ce qu'il
contient : le plus proche l'emporte. *(D348/D360)*

**Déclencheur** — Ce qui lance une opération : l'acte de l'utilisateur,
l'appel de l'API, le calendrier par `every:`, l'événement de données par
`when:`, une expression ou un événement nommé, l'événement de connecteur
par `when: <connecteur>[.<entrée>]`, l'enchaînement par `actions:` ou le
wizard. Six déclencheurs ; la relance depuis la supervision n'en est pas
un. *(D54, D106, D1747)*

**Degré d'autorisation** (`degree:`) — Le niveau d'autorisation d'un
groupe d'utilisateurs, et le plancher d'une opération : `reader`,
`user`, `manager`, `administrator`. Le groupe le porte dans `groups.yml`,
`user` par défaut ; l'utilisateur atteint le degré le plus élevé des
groupes qui lui sont affectés, la composition ne transmet que la
visibilité ; sans groupe, il est un `reader`. Le `reader` lit la
documentation que la confidentialité de ses groupes ouvre, jamais une
liste, un formulaire ou un enregistrement, sauf l'écran que le
concepteur met à son degré. *Ex. : `administration: { degree: administrator }`.*
*(D699, D900, D1140, D1680, D1793, D1794)*

**Défaut du socle** — Une valeur que Syncytium applique quand rien n'est
déclaré : le libellé `${name}`, `reset: never`, l'historisation éteinte.
Les settings le surchargent ; une clé qui ne nomme aucun défaut connu est
une erreur d'ingestion. *(D1175, D1239)*

**Dépréciation** (`deprecation:`) — Le retrait d'une version ou d'un élément, annoncé puis
acquis. Celle d'une **version** est effective : la version est déposée dans
`versions/deprecated/`, et le statut se déclare dans `versions.yml`. Celle
d'un **élément** — un champ, une entité, un module, un type, une méthode,
une surface, un graphique, un composant d'écran, une classe de connecteur,
une opération, un élément de la reprise : la migration déclarée,
l'entité source, la règle — est une proposition, portée par
l'élément dans la version qui le garde : la présence du bloc dit
l'intention, la suppression vient avec une version. Elle dit
toujours le remplacement ou l'abandon ; une beta qui retire l'élément vaut
validation de la dépréciation. Le bloc s'écrit `deprecation:` ; `deprecated`
reste le statut d'une version. *Ex. : `deprecation: pricing.unit_price`, la forme
courte, ou `deprecation: { documentation: "Remplacé par
pricing.unit_price.", to: pricing.unit_price }`.*
*(D340, D650, D1869, D1870, D1871, D1872, D1873, D1875, D1876)*

**Dernière valeur parcourue** — Le repère que le moteur garde, par
entité source, pour reprendre la lecture d'une reprise là où le passage
précédent s'est arrêté ; `reset_coverage` le remet au départ, sans rien
effacer. *(D878, D881, D1030)*

**Description** (`hint`, `label`, `description`) — Information plus ou moins complète permettant d'apporter du contexte à un élément du modèle de données. La description couvre plusieurs fonctions : aide à la saisie, une infobulle, une description courte (`hint` — D840) pour comprendre la nature de l'information, une description détaillée (`description`) pour construire une aide ou un masque d'aide. La description permet également à des outils tiers (comme l'IA) de s'interfacer ou de proposer des constructions de modèles ou de rapports adaptés à un usage.
*Ex. : `hint: { fr: Le code se génère à la création }`.*
*Réserve de vocabulaire : le « hint » d'Android/Flutter désigne le texte fantôme du champ vide — chez Syncytium, c'est le `placeholder`.*
*(D364/D840)*

**Valeur de démonstration** (`placeholder`) — Description visuelle permet de capter l'attention d'un utilisateur sur la validité de la donnée. L'exemple affiché dans un champ vide ; pour une image, l'icône de fond. *(D364/D390)*

**Extraction** (`rgpd.extract(identity)`) — L'opération du socle qui réunit tout ce
qui concerne une personne : depuis les champs qui portent son identité
civile (`rgpd: identity`), les enregistrements trouvés et confirmés,
puis ce que l'arbre de la donnée y relie — les références, les
compositions, l'historique, le journal des accès, les traitements qui
l'ont touchée. Au plancher `manager`, à la demande de l'usager ; le
résultat, une édition à cartouche, journalisée ; la famille `rgpd` des
opérations réglementaires, où `anonymize` entre comme `rgpd.anonymize`.
*(D1149, D1331–D1333)*

**Exploitation** — Ce qui tient l'instance en état de servir : ses
environnements, ses sauvegardes, ses journaux, son nettoyage, ses
commandes. Elle se fait autour de l'application, dans les fichiers des
environnements et par les commandes de `syncytium`. *(D342, D727,
D2098)*

**Exécution à blanc** (Dry-run) — La répétition générale afin de valider la conformité d'une nouvelle version du modèle. Cela ouvre droit à un rapport sur les non-repects ou les impossibilités liés à la migration. Le but est de garantir la stabilité du système et sa continuité de service. *(D120)* Pour une reprise, c'est un passage arrêté après la comparaison : les différences se montrent sans être reportées. *(D649, D1044)*

**Dictionnaire de la donnée** — Le titre de la documentation de
l'information : la donnée du projet par sa structure, ses évolutions,
son origine et son usage ; le dictionnaire des données en est le cœur,
la configuration dépliée son annexe. Il décrit l'exhaustivité de la
donnée là où la fonctionnelle décrit ce qui est accessible à un
utilisateur : la fonctionnelle en est un extrait. Il montre tout, avec
le niveau de confidentialité de chaque information ; seules les clés
`*` (les secrets) n'y sont pas. *(D1243–D1247)*

**Dictionnaire des données** — L'inventaire exhaustif des données de
l'application, lisible, en tableaux — une table par entité, une ligne
par champ : le libellé, le type en clair, l'obligation, le défaut, les
valeurs, l'aide, l'exemple — précédé de sa représentation graphique :
les modules et leurs liens, l'ensemble des entités en diagramme de
classes aux noms seuls (souligné = identifiant, italique = calculé,
« * » = sécurisé ou rgpd, gras = référencé), chaque module en vue
sélective ; construit par Syncytium depuis les propriétés d'explication
de chaque item ; sur demande, une zone par champ montre les valeurs
possibles, les statistiques d'utilisation et la volumétrie — l'entrée
vers une analyse claire de l'information ; ouvert par les deux
glossaires ; une annexe de la fonctionnelle. *(documentation.md §15,
D1179–D1180, D1212–D1216)*

**Avis de sécurité** — Ce que le projet Syncytium publie, par core,
sur son dépôt : la qualification d'une ou plusieurs CVE pour ce core —
la dépendance touchée, si le moteur emploie la partie vulnérable, la
gravité pour Syncytium, le core qui corrige —, dans un fichier signé
que l'instance lit sur autorisation de l'administrateur. Un avis de
sécurité n'est pas une CVE : il la cite et la qualifie. *(D1431,
D1443)*

**Contrat d'API** — Ce que la documentation du développeur donne au
technicien pour chaque version publiée : une console interactive dans
l'application, qui s'authentifie, prend ses paramètres (la version,
« pour le compte de », la langue, l'environnement) et n'affiche que ce
que le compte technique a le droit d'appeler — le chapitre commun en
tête, une section par entité permise, les exemples d'appel lancés
depuis la console, les écarts entre versions ; la même description en
édition pour un compte, ou au format machine. *(D1393–D1402, D1425)*

**Skill (les consignes pour l'IA)** — Le paquet qu'une IA charge pour
écrire ou améliorer une configuration Syncytium : la couche du core —
la grammaire des clés, les règles d'ingestion, les recommandations, les
exemples du socle —, versionnée avec lui ; le complément de la version,
généré depuis la configuration — ses hooks, ses types, son glossaire,
ses conventions — et le texte libre `skill:` du projet, un complément,
jamais un remplacement, décliné par langue — toutes celles de la
version, sinon l'erreur d'ingestion. Générée, déterministe ; lue au
concepteur, exportée en édition machine. *(D1224, D1226, D1409–D1410,
D1472, D1474)*

**CVE** (Common Vulnerabilities and Exposures) — L'entrée du
référentiel public des vulnérabilités : un identifiant
(`CVE-AAAA-NNNNN`), une description, une gravité, les versions touchées
d'un composant logiciel. Écrite par le composant ou par le référentiel,
jamais par Syncytium ; la veille la cherche au dépôt du source, l'avis
de sécurité la qualifie pour un core. *(D924, D1431, D1443)*

**D.A.T. (le dossier d'architecture technique)** — La quatrième
documentation : les inter-connexions de l'application avec son
environnement et le paramétrage externe indispensable — le schéma des
connexions calculé par environnement, les silhouettes des postes informatiques, le
réseau en texte porté par la description de l'environnement ; les
environnements, leurs relations, les flux et les ports ; la liste des
variables d'environnement, les comptes chez les tiers, les certificats ;
le dimensionnement et les dépendances, du core et des hooks, la veille
des CVE par le fichier d'avis de sécurité du dépôt. *(D1134, D1426–D1435)*

**Documentation (la facette)** — Chaque composant porte sa
documentation, comme il porte son affichage ou son stockage ; chaque
type de composant la décline dans chacune des neuf documentations ;
Syncytium assemble. *(D1158–D1159)*

**Documentation de l'information** — La deuxième documentation, pour
la BI, l'IA et le décideur : centrée sur la donnée et la configuration
du projet — ce que l'application sait à une version donnée (le modèle,
les règles, les droits, les réglages, le stockage, les données de
l'instance) et ce que le concepteur a écrit pour le dire. Elle
s'intitule « Le dictionnaire de la donnée » ; son plan est le §4 de
documentation.md. *(D1131, D1241, D1243)*

**Documentation du projet et du support** — La huitième
documentation : le cycle de vie des versions et leur page (le numéro,
le statut, les notes écrites, les écarts calculés — l'état, jamais
l'échéance —, les dates lues à l'instance, les ressources, les droits
d'auteur, les auteurs), le dépôt du
client (aucune clé : l'adresse lue depuis le dossier si elle est
publique, le versionnement calculé, `syncytium init` lit `from:`, la version du core, et récupère
ce core — la documentation est la sienne, D1360–D1361), signaler, demander et questionner — le
support dans l'application : les tickets (anomalie, évolution,
question) du module interne `_assistance`, leurs messages, leur
statut, le groupe gestionnaire désigné par la surface, D1363–D1373 ; la
question répondue va à la F.A.Q. de la fonctionnelle, la paire seule),
le support (un texte écrit sans engagement, les indicateurs statiques et
dynamiques, D1375–D1380).
*(D1133, D1347–D1391)*

**Éclatement et fusion** — Deux transformations d'une migration de
version : un champ de la version antérieure réparti en plusieurs, ou
plusieurs réunis en un seul. Ils s'écrivent dans une règle d'`exchange/`,
par les formules du langage : `extract` et son expression régulière pour
l'éclatement, le gabarit pour la fusion, `"{prenom} {nom}"`. Ils n'ont
pas de grammaire propre. Leur inverse s'écrit, comme celui de toute
formule. *(D4, D6, D1981, D1990, D1997)*

**Édition** — Un extrait figé de la documentation pour qui n'a pas de
compte, préparé par un `manager` ou un `administrator` dans la limite de
ses droits, à cartouche, dans la langue et la version de l'émetteur,
au gabarit des rapports (`template`) ; une beta s'édite sous filigrane.
*(D1142–D1145, D1166)*

**Édition machine** — Le YAML ou le JSON des informations internes et
des items de configuration, sans facette, pour l'analyste et
l'assistant ; le Markdown est le rendu humain. *(D1165)* Depuis D1245, l'annexe du
dictionnaire de la donnée : la configuration entière et dépliée, sans
les clés confidentielles.

**Dossier des fichiers** (`data:`) — Le dossier des fichiers
téléchargés et dédiés à l'application : les binaires, qui ne vont pas
en base. Une clé de l'environnement le nomme, par la variable
`SYNCYTIUM_DATA_DIRECTORY` ; par défaut, `data/`, à la racine du
projet, ignoré du git. *(D161, D2174, D2175)*

**Dossier interne** (`volume:`) — Le dossier, propre à l'application, où le moteur
range tout ce qu'il génère pour une version, la forme compilée en tête.
Il n'est ni versionné, ni poussé sur un git : il ne se confond pas avec
le dossier de la version, dans le dépôt du client, que le concepteur
écrit. Après un arrêt brutal, celui d'une version en cours d'ingestion
est supprimé au redémarrage. Il reçoit aussi les fichiers du détail des
anomalies d'une reprise, que la purge supprime. La clé `volume:` de
l'environnement le nomme, par la variable `SYNCYTIUM_VOLUME_DIRECTORY` ;
par défaut, `volume/`, à la racine du projet.
*(D329, D2154, D2164, D2171, D2174, D2175)*

**Double fonctionnement** — La période où l'application legacy et
Syncytium fonctionnent ensemble, la source de vérité étant dans
Syncytium. C'est le cadre d'une alternative aux passages de reprise,
proposée au concepteur : des triggers marquent les modifications dans
la base du legacy, un outil les écoute et les transmet à Syncytium par
ses API. Syncytium arbitre : une modification du legacy que ses règles
refusent est refusée ; l'opérateur la corrige dans le legacy, ou
utilise Syncytium. La méthode est douce ; ses règles de
transformation se traitent en dehors de Syncytium. *(D2147–D2149)*

**Droit d'action** (`allow:`) — Qui peut créer, lire, modifier,
supprimer un enregistrement, ou déclencher une opération. Une règle à
trois propriétés : `enable`, la règle générale ; `group`, les groupes
visés, `[all]` par défaut ; `when`, la condition d'activation. Trois
écritures équivalentes : la liste des actes permis, l'acte vers un
booléen, l'acte vers sa règle. Par état sur le champ du cycle, ou en
bloc libre à tous les étages — l'application (`version.yml`), le module,
l'entité, le champ, l'écran, le template — , le plus proche l'emporte ;
absent, tout est permis ; `read` absent d'un état le masque. *Ex. :
`allow: { update: [commercial, achats] }`.* *(D422, D423, D700, D886,
D1795, D1796)*

**Drill-down** (`drill:`) — Le clic sur un graphique, qui ouvre la liste
des éléments derrière la valeur. Il n'existe que déclaré. *(D242, D519)*

**Emplacement libre** (`_`) — La place d'un tableau de bord que
l'utilisateur remplit lui-même, avec les widgets de son choix. *(D556)*

**Empreinte d'une version** — La trace du contenu du dossier d'une
version, calculée à l'ingestion et consignée au registre des versions.
Elle ne décide de rien : recalculée à chaque chargement, elle révèle une
configuration changée sous le même numéro, par une trace au journal.
*(D920, D927)*

**Enregistrement** — Une occurrence d'une entité : tel client, telle
commande. Il a son identité fonctionnelle, celle que l'entité déclare,
et son identité technique, invisible. *(D141, D142)*

**Entrée** — Le passage d'un utilisateur dans l'application : le
connecteur d'authentification vérifie qui il est et ses groupes, le moteur
ouvre une session de l'interface ; l'API n'a pas de session, chaque
requête porte sa preuve. Trois conditions, contrôlées par le connecteur :
actif, dans le groupe de l'application, dans l'un de ses groupes. *(D692,
D917, D1792, D1793)*

**Entité source** (`sources/`) — Une table, un fichier ou une feuille du
système d'origine d'une reprise. `sources/` la décrit dans la grammaire du
méta-modèle, colonne par colonne : lue, ou écartée avec son motif.
*(D652, D947, D966, D1909)*

**Entité** (`entity`) — Un objet du métier ou une table dans un modèle relationnel : le
client, la commande, le produit. Chaque entité a ses
champs, ses règles, sa représentation, ... *(D347)*

**Énuméré** (`enum`) — Un type dont les valeurs sont listées, `values:` :
chacune a sa clé stockée, son libellé par langue, sa description, son
icône. L'ordre de déclaration est l'ordre de tri.
*Ex. : `values: { thermique: { label: Thermique } }`.* *(D130, D387–D388)*

**Environnement** (`environments/`) — Un cadre d'exécution hermétique : le staging
(l'essai), la production active (le quotidien), la passive (le
secours). Chacun a ses connecteurs et ses journaux. Un environnement vise à tester de nouveaux concepts, évolutions ou corrections d'anomalie sans impacter les autres environnements. Cela suit une règle bien définie (Staging avec Production). Ici, la production active/passive permet de synchroniser les informations entre les 2 environnements afin de faciliter en cas d'interruption de l'infrastructure sur l'un, une bascule quasi-automatique sur l'autre. *(D342)*

**Estampille** — La marque de version que la base porte, sur deux
axes : la version de la description et celle du moteur. Le moteur la
contrôle à chaque démarrage : à jour, il sert ; en retard, il migre ; en
avance, il refuse ; absente ou corrompue, il initialise ou il refuse.
*(D93, D678)*

**État hiérarchique** (`states:` sur le parent) — La position d'un
enregistrement dans une hiérarchie d'héritage : le prospect devient
client, le tiers est client **et** fournisseur. « Un état hiérarchique
est déjà un statut » : les positions montent au cliquet (la première
condition vraie franchit, l'acquis se garde), redescendent par l'acte
explicite, se cumulent en branches. *(D144–D147, D353–D355, D424)*

**Facette** — Un des modes de représentations d'un type de données : la logique (la valeur
vraie), le stockage physique, l'affichage, la forme d'API ou la nature du champ CSV. Par
extension, un des visages d'un composant ou d'une surface dans chaque document : la
documentation est une facette de tous les composants. *(D119, D1158)*

**Facette documentation** — Ce qu'un composant livre à chaque
documentation générée : la documentation est une facette des
composants, chaque type de composant décline dans chaque type de
document, Syncytium assemble. *(D1158, D1159)*

**Famille de connecteurs** (`type`) — Le contrat d'un connecteur, défini
par le socle : neuf familles, `storage`, `smtp`, `file`, `directory`,
`location`, `authentication`, `siren`, `webhook`, `llm`, chacune avec ses
méthodes. Le concepteur n'en ajoute pas, il ajoute une classe.
*(D605, D619, D1716)*

**Feuille** — Un composant qui rend un champ : la saisie d'une valeur,
le choix ou le regard d'un objet. Le composant par défaut d'un type
porte le nom du type. *(D456, D458)*

**Filigrane** — La marque de fond de page d'une édition de beta,
« Beta vx.y.z.w » par défaut, personnalisable ou absente. *(D1145)*

**Fonction** — Une opération du langage qui prend des valeurs en arguments et
rend une valeur, ou plusieurs valeurs nommées. Toute fonction est une
méthode d'un type (D1674). Le catalogue est en anglais ; chaque type emmène
les siennes, un hook de type en ajoute, par ses méthodes, `methods:`.
*Ex. : `left(code, 3)`, `ifnull(remise, 0)`.* *(D301, D571, D579, D593)*

**Fonction d'agrégation** — Une méthode d'une collection qui en résume
les éléments en une valeur : `sum`, `count`, `avg`, `min`, `max`, `first`,
`last`, `any`, `all`, `list`. Celle qui porte une valeur se lit
« valeur if condition ». À ne pas confondre avec l'agrégat, l'enregistrement
et ce qu'il possède. *Ex. : `lignes.sum(montant if statut = "en_cours")`.*
*(D580, D887, D1564, D1575, D1576)*

**Format d'écran** (`screen:`) — Le support sur lequel une surface
s'affiche : un format, `pc`, `tablet` ou `smartphone`, suivi ou non
de son orientation, `pc[landscape]`, `pc[portrait]`. Sans orientation, le
format vaut pour toutes ; sans `screen:`, la surface vaut pour tous les
formats. Syncytium déduit le format de la zone d'affichage disponible ;
quand elle change de taille, l'application bascule d'un format à
l'autre, et les composants se déclinent d'eux-mêmes. Un format
qu'aucune surface n'autorise est une erreur d'ingestion, parmi les
formats que la version porte (`version: { screen: […] }` dans les
settings) ; hors de ces formats, l'application n'est pas disponible.
*(D250, D450, D1613–D1617)*

**Forme courte, forme longue** — Deux écritures d'une même clé : la
valeur seule, tout le reste au défaut, ou le bloc qui détaille ses
propriétés. Un champ, une règle de validation, un paramètre ont les deux.
Voir Type court. *Ex. : `lieu_achat: text[..60]` ; `- rule: … message: …`.*
*(D356, D590, D1116–D1117)*

**Formulaire** (`forms:`) — La surface d'un enregistrement, aux cinq
usages : créer, lire, modifier, supprimer, consulter l'historique. Il
s'appelle `record` par défaut. *(D199, D788, D1645)*

**Frontière d'extension** — Une limite que le moteur impose au code
ajouté à Syncytium : un hook lit et écrit le modèle par la librairie
d'exploration, jamais la base ; il n'appelle que les connecteurs qu'il
a annoncés ; au navigateur, il ne reçoit jamais le `private` ; il ne se
rejoue pas de lui-même. Le socle passe par la même frontière.
*(D52, D57, D66, D572, D599, D913)*

**Faible affluence (période de)** (`low_traffic:`) — Un moment où l'application sert
peu : peu de tâches, peu d'appels, peu de connexions. Le moteur
l'attend pour jouer une migration de version, afin de réduire l'attente
qu'elle cause. Il la choisit par une analyse statistique de
l'historique, sur des créneaux de vingt-quatre heures : le créneau
horaire le moins fréquenté de la journée, de la durée du laps de temps.
Trois paramètres la règlent, au fichier de l'environnement :
le laps de temps, `delay:` ; le nombre de connexions simultanées au
plus, `connections:` ; la plage de dates glissantes, `window:`, une
semaine par défaut. Les deux premiers se calculent sur cette plage, ou
se déclarent quand l'historique ne suffit pas. La description, elle,
est contrôlée dès le dépôt. *(D7, D2163, D2164, D2169, D2177–D2179)*

**Fusible** — Une limite que le moteur pose à une exécution, pour qu'un
traitement qui s'emballe ne prive pas les autres du service : le délai
d'une fonction complexe, la file des tâches, le temps de repos d'une
opération, la limite des appels, et le délai d'un hook de calcul.
*(D55, D58, D104, D105)*

**Gabarit** — Un texte à trous, dont les accolades citent des valeurs :
le message d'une validation, le visage d'une entité, le libellé d'un
champ. *Ex. : `"{code} — {nom}"` ; `La vente du {date_vente} précède
l'achat du {date_achat}.`* *(D397, D1106, D1181)*

**Gabarit d'import** — Le fichier CSV attendu par l'écran d'import,
généré par la documentation pour chaque entité importable, par langue :
les en-têtes en libellés, pour chaque colonne le type en clair, le
masque, l'obligation, les valeurs permises, la valeur par défaut, la
clé de rapprochement ; une ligne d'exemple faite des `placeholder:` ou
des valeurs par défaut ; l'export miroir en est la mise en page.
*(D234–D237, D1211)*

**Glossaire (de l'application)** — Deux glossaires ouvrent le
dictionnaire des données : **celui des termes**, écrit par le concepteur
(`glossary:` dans `documentation.yml` du projet ou du module — les
termes du métier et leur définition) ; **celui des types**, calculé
depuis les types personnalisés ; tous deux servent le traitement
sémantique. Une annexe de la documentation ; un terme est une liste de
mots, le singulier et le pluriel, dans toutes les langues de la
version sinon l'erreur d'ingestion ; dans l'application, la définition
s'affiche au survol de la première occurrence du terme dans la page.
*(D1179–D1180, D1183–D1184, D1197, D1475)*

**Graphique** (`charts:`) — Le composant qui résume des données en une
image : la courbe d'une évolution, les barres d'une comparaison, le
chiffre clé, le tableau croisé. Il se déclare une fois, dans le bloc
`charts:` d'une entité, et se réutilise dans un widget, un formulaire
ou un tableau de bord. *Ex. : `chart.bars`, `kpi`, `pivot`.*
*(D239, D243, D512)*

**Group by** (`group(champ, …)`, `group:`) — Le regroupement d'une
liste par les valeurs d'un ou plusieurs champs : une cellule par
combinaison, l'agrégat qui suit s'évalue par cellule et le résultat est
un hypercube aux dimensions des champs. En méthode dans une formule, ou
en propriété d'une association dérivée, à côté du tri (`sort:`).
*Ex. : `mouvements.group(emplacement, article).sum(…)`.* *(D1015–D1017)*

**Groupe de champs** (dans `fields:`) — Une clé de la carte des champs
qui porte `title:` et `fields:` sans `type:` — ses champs en place ou
dans un fichier référencé ; nommée, titrée par langue, ordonnée : le
modèle reste plat, les noms de champs s'adressent sans le groupe. Le diagramme en fait un compartiment, le dictionnaire une
section, le formulaire par défaut un onglet ; les champs hors groupe
forment le groupe implicite, en en-tête de l'écran. *(D1273, D1279)*

**Groupe de l'application** — Le groupe du système d'authentification qui donne le droit d'entrer dans l'application, associé dans le module d'authentification comme les groupes nommés et `administrator`. Un utilisateur qui se connecte doit être actif dans le système, présent dans ce groupe et dans l'un des groupes de l'application ; privé de ce droit, il n'entre pas, même présent dans un autre groupe. Le groupe est géré par le connecteur d'authentification, qui contrôle ces conditions ; il est une porte d'entrée, sans rôle dans l'application. *(D1792, D1793)*

**Groupe d'utilisateurs** (`group`, `groups.yml`) — Un ensemble nommé de personnes,
brique des droits : la confidentialité, la visibilité d'un historique,
les destinataires d'un rapport. Un groupe peut en contenir d'autres :
un membre du groupe contenant voit tout ce que voient les groupes qui le
composent. Syncytium ne gère pas dans sa configuration les liens directs avec les utilisateurs. Syncytium manipule dans sa configuration des groupes. Les utilisateurs sont associés par un concepteur ou par une passerelle avec un système d'authentification. L'association d'un groupe à un groupe du système d'authentification — le GUID d'un groupe Entra — se saisit dans une interface du module d'authentification, dans les propriétés que fournit le connecteur, jamais dans la configuration (D1788) ; ses valeurs s'enregistrent dans le module `_administration` du méta-modèle (D1789).
Le groupe porte **le degré d'autorisation** (`degree:` — `reader`,
`user`, `manager` ou `administrator`, D699/D1140 — le `reader` lit la
documentation sans accéder au détail) ; un compte sans groupe est un
`reader` (D1793, qui amende D699). Le groupe `administrator` est fourni par le socle ; son nom est réservé, sa déclaration refusée (D712, D1790).
*Ex. : `managers: { degree: manager, groups: [accounting, sales_team] }`.* *(D26/D414/D699)*

**Héritage** (`inheritance:`) — Le lien qui fait d'une entité l'enfant
d'une autre : l'enfant reçoit les champs du parent et ajoute les siens,
dans une seule table. Un enregistrement progresse dans la hiérarchie en
gardant son identité : le tiers devient client. *Ex. : `inheritance:
tiers`.* *(D143–D146, D353)*

**Historisation** (`history`) — La mémoire d'une entité : chaque
modification photographie l'agrégat entier. On en règle la profondeur :
tout (`perpetual`), une période (`temporal[365]`), les dernières
modifications (`update[10]`), rien (`false`). *(D168/D411)*

**Hook** — Le prolongement par code : un type, un composant graphique, une
opération ou un connecteur sur mesure, écrits contre le contrat de Syncytium. Le hook rend transparent l'usage de développements spécifiques à un projet. De façon homogène, Syncytium fournit un cadre d'exécution et pour ne pas à avoir à tout recréer, Syncytium fournit déjà un ensemble de Hooks.Les types de champ, les composants graphiques, les écrans de saisie, les formats CSV ou Excel fournis avec Syncytium sont des hooks. Quatre familles : le type, le composant, l'opération, le connecteur ; la fonction est une méthode du type, le style et la langue ne sont pas des hooks. *(D52/D408, D1671, D1672, D1702)*

**Horodatage** (`datetime[timestamp]`) — Un instant absolu, stocké en
temps universel et affiché à l'heure de chacun. S'oppose à la valeur
**brute**, qui reste ce qu'on a écrit — une échéance au 1ᵉʳ juillet
reste au 1ᵉʳ juillet. *(D220)*

**Identité** (`identity:`, `identities:`) — Voir Clé fonctionnelle et
Identité technique. *(D142, D1170)*

**Identité acquise** — Une identité qui ne vaut qu'une fois ses champs
remplis, comme un numéro attribué à la validation. La première identité
d'une entité est celle de naissance, l'identité principale ; les
suivantes sont acquises, des identités secondaires qui se construisent
avec l'usage. À la reprise, la clé principale est le lien principal ; la
clé secondaire s'associe à l'enregistrement dès qu'elle est définie.
Voir Clé fonctionnelle. *(D1171, D1953)*

**Identité technique** — Le matricule interne et invisible d'un
enregistrement (un UUID), qui ne change jamais — même renommé, même
anonymisé. C'est lui que les références retiennent. *(D142)*

**Ignoré** (`ignored`) — Dans la description d'une source, l'état d'une
table ou d'une colonne comprise et écartée volontairement : elle compte
dans la complétude du schéma, pas dans la couverture. En forme courte,
`<nom>: ignored` ; en bloc, la propriété `ignored: true`, `false` par
défaut. *(D657, D868, D947, D1909)*

**Implémentation** — L'architecture technique et le développement de
Syncytium : la concrétisation du projet. Les spécifications sont une
base de travail partagée avec la communauté ; une autre équipe peut se
les approprier et développer sa propre solution.
*(D2217 ; D314, D1823)*

**Inactivation** — La suppression dans Syncytium : l'enregistrement
devient inactif, sort des listes par défaut, reste lisible et cité ;
l'effacement réel est une purge distincte. *(D137–D141)*

**Ingestion** — Processus visant à convertir une version de
configuration en une entrée dans le moteur exploitable par toutes les
composantes de l'application (API, Écrans, CSV, ...). Elle contrôle la
description en entier, la convertit, joue à blanc la migration des
données, puis active la version ; une erreur d'ingestion refuse la
version, et l'application continue sur celle en service. Elle se compare
à une compilation à chaud de l'application : `from:` décrit le cadre et
le compilateur utilisé, la configuration est le code source, la logique
interne le programme compilé ; l'ingestion est l'enveloppe qui garantit
le bon fonctionnement de l'application.
*(D327, D328, D330, D1974, D2134)*

**Invariant de sécurité** — Une règle que toute implémentation de
Syncytium devra prouver, décision par décision : ce que le socle garantit
quoi que la configuration déclare. Treize, la liste de contrôle du
chapitre 7. *(D1823)*

**Installation** — Syncytium mis en place pour un environnement, une
installation par environnement : une de production, une de
préproduction, une de staging. Elle a besoin d'une ou de
plusieurs instances d'exécution. *Ex. : l'entrepôt en a deux, la
production et le staging.*
*(D16, D2208, D2219, D2221, D2238)*

**Instance d'exécution**, ou **instance** — Un serveur que sert un
démarrage de Syncytium : elle fait fonctionner une version de la
description, dans une installation. La production a la sienne sur
`latest`, la dernière version de production, qu'elle suit toujours ;
une version antérieure
peut fonctionner à côté, par la compatibilité ascendante, pour
vérifier un comportement. Chaque version `beta` a la sienne, sur le
staging ; la version en préproduction a la sienne. Elle se lance en
précisant sa
version, qui précise l'environnement ; son nom, libre, se donne au
lancement : `Prod`, `UAT`, `MonApp`. *(D2208, D2219, D2224, D2234)*

**Instance de la base de données** — Le modèle et ses données, tels
qu'un connecteur storage les porte : ce que `create_instance` crée. Une
version désigne la sienne par un pointeur ; une migration de version en
prépare une nouvelle, à côté de l'instance en service. À distinguer de
l'instance d'exécution, le serveur qui fait fonctionner une version. *(D680, D2138, D2145)*

**Instance passive** — L'instance qui double la production et prend le
relais si elle tombe. Dormante, elle ne sert rien en temps normal ; la
réplication l'alimente, aux mêmes versions et configurations que
l'active ; la bascule est manuelle. *(D114, D724, D744)*

**Instantané** — La photographie complète d'un agrégat à une date,
rangée dans l'historique. On la consulte, on ne la modifie pas.
*(D169)*

**Interpolation** (`${…}`) — L'écriture qui cite une déclaration nommée
de la configuration à la place d'une valeur : une variable de
l'environnement, un chemin de la structure ; un profil de
confidentialité se cite par son nom, sans interpolation (D1798).
*Ex. : `host: ${ENTREPOT_HOST}`.* *(D321, D802)*

**Journal** (`logging:`, `logging.yml`) — Le fichier où le moteur
écrit ce qui se passe dans l'instance, à l'un de six niveaux :
`verbose`, `debug`, `info`, `warning`, `error`, `exception`. Un par
environnement, dans la langue technique ; il porte les événements de
sécurité, jamais un secret, et se lit hors de l'application. Le journal
d'accès reste au reverse proxy. *(D343, D737, D800, D925, D926)*

**Langage d'expression** — La langue unique des formules : calculs,
validations, filtres, gabarits.
*Ex. : `lines.sum(amount if quantity > 0)`.* *(D90/D301, D1570)*

**Langue apportée** — Une langue que le core ne porte pas et qu'un
projet apporte : son catalogue, complet, construit par `syncytium
language` depuis une langue de référence et traduit item par item —
le catalogue du core seul, les textes du projet la portent comme toute
langue de la version (D1101) ; **pas un hook** : un composant de
langue porté par le socle, déclaré par son code, son catalogue dans
`languages/<code>/` (en proposition) ; incomplet, une erreur
d'ingestion ; elle peut être la langue technique. *(D1465–D1466,
D1671)*

**Langue technique** — La langue des journaux, des traces et du
catalogue des erreurs techniques d'une instance : définie à la
configuration — `language:` de `syncytium.yml` —, non modifiable ;
l'une des langues du core ou une langue apportée par le projet.
*(D1460, D1465, D1473, D1531)*

**Lecteur (de la documentation)** — Un rôle, non une personne : douze
rôles lisent la documentation, chacun sous ses droits (D1139–D1147).
Le **concepteur** (il écrit la configuration), l'**administrateur**
(`administrator`), le **responsable métier** (`manager`),
l'**utilisateur** (`user`), le **décideur** (`reader`), l'**analyste**
(la BI, un compte à son degré), l'**assistant** (le chat, aux droits
de qui l'interroge), le **technicien** (les API, un compte technique),
l'**usager** (la personne dont les données sont traitées — une
édition sur sa demande), le **DPO** (l'auditeur aussi), l'**hébergeur**
(`reader` ou une édition), le **prospect** (le partenaire aussi — le
mode public). *(D1148, D1152)*

**Littéral** — Une valeur écrite en dur dans une formule : un texte entre
guillemets ou apostrophes, un nombre au point décimal, une durée, un booléen,
une date. Une unité ou une devise s'écrit entre guillemets ; une clé reste nue.
*Ex. : `"soldee"`, `6.55957`, `180d`, `true`, `date("2026-01-01")`.* *(D1579, D1581)*

**Libellé** (`label`) — Le nom d'une chose dans la langue de
l'utilisateur. *Ex. : `label: { fr: Client }`.* Sans lui, le gabarit du
socle `${name}` : la clé de la configuration, que rien ne surcharge
(D1181). Le même mot nomme le dictionnaire de libellés du module —
`label:` dans module.yml — que le menu (le nom d'un sous-menu) et les
champs référencent par leur clé (D440, D1236). *(D217/D465, D1181,
D1236)*

**Ligne d'exécution** — Ce que le moteur garde de chaque passage d'une
reprise : son état, ses horodatages, l'instantané de ce qu'il a exécuté,
ses compteurs et ses indicateurs. Elle se garde sans délai : elle trace
la qualité dans le temps. *(D1054, D1056, D1068, D1079)*

**Lien n-aire** (`list of [a, b]`) — Un lien dont chaque élément combine
plusieurs entités nommées, et parfois une valeur typée ; chaque
combinaison est une cellule qui porte ses champs.
*Ex. : `list of [emplacement: stock.emplacement, article: technique.article]`.*
*(D402, D897–D898)*

**Liste (type)** (`list of`) — Un champ à plusieurs valeurs du même
type. *Ex. : `phones: list of phone`.* Sur un nom d'entité, elle
devient la composition. *(D166/D362)*

**Liste (la surface)** (`lists:`) — La porte d'entrée de l'entité : ses
enregistrements en tableau ou en widgets, la recherche, le tri, les
opérations. À ne pas confondre avec la Liste (type). *(D486, D492)*

**Logique interne** — La forme compilée d'une description, que le
moteur exécute : l'ingestion y convertit les fichiers une fois pour
toutes. Les fichiers sont ensuite inertes ; la forme compilée est gardée
au dossier interne, prête à l'emploi à la relance. *(D327, D329)*

**Mail des faits marquants** — Le résumé d'exploitation que Syncytium
envoie, au rythme choisi : les utilisateurs connectés, les erreurs et
les avertissements, les changements de l'état de santé. Il annonce
aussi la bascule d'une version, avec ses écarts. *(D733, D2139)*

**Mapping** (`mapping:`, `mapping/`) — Les règles de correspondance qu'une
**migration** applique pour porter les données d'une description vers une
autre. Syncytium les calcule pour une **migration de version** ; le
concepteur les écrit pour une **reprise**, une règle par fichier de
`mapping/`. *(D632, D646, D647, D1882)*

**Marquage RGPD** (`rgpd:`) — La facette d'un champ, ou du type qui le
porte, qui dit ce qui relève du règlement : `personal`, la donnée
personnelle ; `sensitive`, l'article 9, auditée d'office ; `consent`, le
traitement au consentement ; `identity`, l'identité civile d'une
personne, le nom, le prénom, la clé d'association de l'enregistrement à
ses données personnelles, sans unicité. Quatre valeurs, aucune forme
courte. Le registre des traitements, l'anonymisation et l'extraction s'en
déduisent. *Ex. : `nom: { type: text[..40], rgpd: identity }`.* *(D695,
D1178, D1332, D1806, D1807)*

**Masque d'explication** — L'aide en ligne tissée dans l'application :
la documentation fonctionnelle de l'écran servie en place — la
description de la surface, puis, pour chaque champ qui en a, son
`hint:` et, au détail, sa `description:` ; un champ sans l'un ni l'autre
n'y est pas, son nom suffit ; la `description:` de tout composant
graphique — un kpi, un graphique, une section — y entre de même. Le
« ? » le montre, mène à la page de l'écran et porte l'assistance. À ne
pas confondre avec le masque de saisie. *(D209, D1190–D1193)*

**Masque de saisie** (`mask`) — Le gabarit d'une valeur au clavier :
`"C-999999"`, `"00 00 00"`, `"0.00 h"`. Il guide la saisie et fixe le
format. À ne pas confondre avec le masque d'explication. *(D260)*

**Matrice calculée** — Un hypercube porté par une formule plutôt que
par des données : la règle de contrôle du stock, emplacement × article
= la somme des entrées moins la somme des sorties des mouvements.
*(D1014)*

**Matrice de conversion** — Pour une mesure ou une durée, la table des
coefficients entre unités. Le type fournit les matrices standard ; chaque
champ a la sienne ; les données apportent des unités supplémentaires avec
leur coefficient ; la conversion suit le chemin, dans les deux sens.
*Ex. : la plaque d'un article vaut 12,5 kg.* *(D975–D983)*

**Menu** (`menu.yml`) — La carte des entrées d'un module, dans l'ordre
d'affichage. Chaque entrée porte son libellé par langue et son lien,
l'adresse d'une liste, d'un formulaire, d'une opération, d'un wizard ou
d'un tableau de bord ; un sous-menu porte ses entrées.
*Ex. : `link: banque.ecriture[pointage]`.* *(D351, D439, D1237)*

**Méta-modèle**, ou **modèle de données** — Les deux termes disent la
même chose : les modules, les entités et les champs qu'une application
déclare. Le méta-schéma en est la description complète, avec la
grammaire qui l'écrit. *(D2219 ; D322, D652)*

**Méta-schéma** — La description complète d'un modèle de données —
modules, entités, champs — **et la grammaire utilisée** pour les
écrire. Chaque version porte un méta-schéma. *(D322)*

**Méthode** — Une fonction qu'un type expose sur ses valeurs :
`isbn.check()`, `stock.sum(quantity)`. Toute fonction du langage est une
méthode de son type ; un type ajouté par un hook décrit les siennes dans
sa fiche, sous `methods:`, une par clé, chacune avec sa signature, sa
documentation et son code. *(D1674, D1676, D1700, D1702)*

**Message construit** — Le texte de l'anomalie d'une validation écrite
sans `message:` : la règle citée, les valeurs qu'elle met en cause, la clé
de l'enregistrement. Chaque opérateur a son label au catalogue des textes
du moteur, `_syncytium.<opérateur>.validation`, un gabarit que le projet
peut traduire ou réécrire sans toucher au code de Syncytium ; `not`,
`and`, `or` et `xor` assemblent les messages de leurs membres. Le
`message:` d'une validation est donc facultatif. Un second label,
`_syncytium.<opérateur>.description`, traduit la règle en clair pour la
documentation. *(D1116, D1944–D1948)*

**Migration** (`migrations:`, `migrate`, `_migration`) — Porter les données
d'une description vers une autre. Elle a deux origines : la version
antérieure de l'application, c'est la **migration de version** ; une
source, un système précédent, c'est la **reprise**. Dans les deux cas elle
applique un **mapping**. Un troisième usage ne migre rien : la
**rétro-conception**. Un fichier, `migration.yml`, décrit et nomme les
processus de migration, chacun pour un connecteur d'origine ; ils
s'exécutent dans l'ordre alphabétique de leurs noms. Une reprise un pour un s'écrit en
forme courte, `<processus>: <connecteur>` ou
`<processus>: <connecteur>[<entité>]`, plusieurs entités séparées par une
virgule : le connecteur se décrit, le mapping est champ à champ. La clé
`migrations:`, l'opération `migrate` et le module interne `_migration` en
portent le nom. *(D3, D646, D1031, D1882, D1888, D1895–D1897, D2025, D2027)*

**Migration de version** — La migration dont l'origine est la version
antérieure de l'application. Syncytium calcule les correspondances depuis
les écarts entre les deux versions, à chaud ; le concepteur n'écrit que ce
que le calcul ne devine pas, comme un renommage. C'est une forme courte :
la version antérieure se décrit elle-même, le mapping est champ à champ.
Ses règles de mapping, quand il en faut, se définissent dans `exchange/`.
Le `from:` écrit de son processus est leur garde-fou : une règle oubliée
à la version suivante est refusée à l'ingestion.
Elle suit le même protocole qu'une reprise : seule l'origine change.
*(D3, D5, D632, D647, D1882, D1968, D1971, D1981, D1983, D1989)*

**Migration silencieuse** — La migration que Syncytium porte lui-même,
sans intervention du concepteur. Entre deux versions : sans règle sous
`exchange:`, elle se déduit et s'effectue seule. Le mot ne désigne pas
la prise de relais d'une application existante : c'est la
**rétro-conception**. *(D631, D1908, D2026, D2027)*

**Mode pause** — L'état de Syncytium le temps de la bascule d'un
passage de reprise : les tâches, les lectures et les écritures sont
arrêtées. La bascule se fait dès qu'aucune tâche ne tourne ; une
demande arrivée pendant la pause est mise en attente ; la suite reprend
après la bascule. Une reprise modifie l'instance courante : la pause
garantit que la transaction des mises à jour reste cohérente d'un bout
à l'autre. *(D2142–D2144, D2146)*

**Mode safe** — Un mode d'exécution choisi au lancement de
l'application : le module d'administration seul, ouvert au compte de
secours. La porte de secours quand le bris de glace ne suffit pas :
les droits sont verrouillés, la configuration est cassée ; toujours
tracé. *(D718, D745, D2163, D2192)*

**Mode d'un champ** (`mode`) — Son mode d'écriture : modifiable
(`editable`), lecture seule (`read-only`), écrit une fois pour toutes
(`write-once`). *(D364)*

**Mode public** (`visibility:`) — La page de présentation de
l'application, construite par défaut et diffusable sans aucun droit ;
`visibility: public | private | promotional` au projet — la
documentation en mode public, rien, ou la page de présentation seule.
*(D1150–D1151)*

**Application** (`application`) — Une application décrit le cadre d'exécution d'une instance. Elle fournit une solution à une question de gestion et/ou d'organisation d'entreprise (ERP, Gestion de stock, Gestion bancaire, ...).

**Module** (`module`, `module.yml`) — Une part de l'application : ses
entités, son menu, sa page d'accueil — la donnée et l'expérience
ensemble. Un module décrit une partie fonctionnelle d'une application (aussi appelée module fonctionnel) comme pour un ERP : la gestion ADV, le référentiel des produits, la gestion et la planification de la production, ...
*(D347/D416)*

**Module d'administration** (`_administration`) — Le module interne
par lequel l'administrateur règle l'application en service : les
réglages, les comptes, les sessions, l'audit, les tâches, les
migrations, la santé, la sauvegarde. Syncytium construit et maintient
son menu ; il exige le degré `administrator`, l'affectation ne suffit
pas. *(D710, D711, D751, D1789)*

**Module interne** (`_syncytium`, `_migration`, `_administration`,
`_assistance`, `_chat`) — Un
module servi par Syncytium, jamais déclaré par l'application ; son nom
commence par `_`, le préfixe des modules internes, et Syncytium refuse
ce premier caractère aux modules d'application. *(D1029)*

**Moteur** — Le programme de Syncytium. Il lit la description d'une
application, la convertit dans sa logique interne, puis sert
l'application : ses écrans, ses API, ses opérations. Après l'ingestion,
les fichiers de la description ne sont plus que la trace de ce qui a été
publié. *(D327, D329, D1784)*

**Mono-poste** — L'installation d'une application sur un seul poste
informatique, sans authentification : un compte unique, le groupe par
défaut, le degré `administrator`. *Ex. : la banque, l'application d'un
foyer.* *(D759, D1114, D1621)*

**Nœud** — Un composant placé dans l'arbre d'une surface. Il a un nom
unique, des propriétés, des items, et reçoit un contexte :
l'enregistrement, le champ, les opérations, l'utilisateur. Tout nœud a
la même signature, en sept traits. *(D455, D566)*

**Nom stable** (`alias:`, au connecteur storage) — Le nom, constant d'une
version à l'autre, sous lequel un storage publie l'instance en service,
par des synonymes et des vues, pour les lecteurs qui ne passent pas par
Syncytium : une application tierce, un outil de BI. C'est une option du
connecteur, et une facette de la description du modèle ; il suit le
pointeur à la bascule et à la restauration. `alias:` couvre le même
concept que l'alias d'une entité source : un nom par lequel on garde
toujours le même lien. *(D1260, D2139–D2141)*

**Normalisation** (`normalize:`) — L'expression appliquée à une valeur à
la frontière, quand elle entre. *Ex. : `normalize: me.trim()`, les blancs
retirés.* *(D870, D872, D991, D1921)*

**Nul** (`null`) — L'absence de valeur, qui ne se confond pas avec la chaîne vide.
Stocké, il est légitime ; évalué dans une expression, c'est une anomalie, sauf
par le test `is null` ou la fonction `ifnull`. *Ex. : `date_vente is not null`.*
*(D303, D308, D310, D1551, D1573–D1574)*

**Opérateur** — Une fonction du type à l'écriture symbolique : les opérateurs
numériques (`+`, `*`, `**`…), les comparateurs (`=`, `<`, `in`, `is null`…) et
les opérateurs logiques (`not`, `and`, `xor`, `or`), chacun à sa priorité.
*(D577, D581–D582, D1571)*

**Opération ensembliste** — Une méthode qui combine deux collections du même
type : `union`, `intersect`, `except` — ce que l'une a et l'autre pas — et `xor`,
ce qui n'est que d'un seul côté. Le résultat retire ses doublons. À ne pas confondre
avec l'opération d'une entité. *Ex. : `lignes.article.except(depot.niveaux.article)`.*
*(D1575)*

**Opération** — Un verbe déclaré sur une entité, au-delà du
créer-modifier-supprimer : valider, envoyer, clôturer. Sa déclaration
est une suite d'actions ; son exécution, suite à un déclencheur, est une
tâche. Sous droits, et déclencheur possible d'un changement d'état.
*(D148, D1750)*

**Orphelin** — Un fichier de la configuration qu'aucune clé ne cite par
`~{…}`. Le traceur `tools/orphans.py` les liste. *(D956, D1240)*

**Paramètre** — Une valeur réglable et nommée, que les expressions lisent
par `context.settings.<nom>`. Il a un mode, statique ou dynamique —
surchargeable à chaud par l'administration —, un type et une valeur par
défaut. Les hooks décrivent les leurs dans leur contrat, le socle a les
siens ; un paramètre libre en forme courte est un texte statique.
*Ex. : `taux: { mode: dynamic, type: decimal, value: 20 }`.*
*(D588–D590, D1535)*

**Partie au point** — Une composante d'une valeur, atteinte par le
point : une fonction du type. *Ex. : `montant.currency`, `date.month`,
`adresse.latitude`, `fichier.size`.* *(D772–D773)*

**Partition** (`partition:`) — Le découpage physique de la table d'une
entité selon un ou plusieurs champs, par période pour une date.
*Ex. : `partition: date_comptable[year]`.* Sur une entité source, le
même mot découpe la lecture d'une reprise : le crochet porte en plus la
plage relue à chaque passage, `partition: MVCJMVT[month - 3]`, ou
`partition: LCKTNUMERO[10000]`, les dix mille derniers numéros distincts.
*(D878–D880, D1293, D1300, D1927, D1929)*

**Passage** — Une exécution d'une reprise de données (`migrate`) : la
lecture, les cinq phases de contrôle, la comparaison, la bascule ; sa
ligne d'exécution garde l'état, les compteurs et les indicateurs.
*(D667, D1033, D1054)*

**Parcours guidé** — Le tour généré des écrans, module par module dans
l'ordre du menu, depuis les descriptions et les aides ; fondu dans les
scénarios des personas, dont il est le squelette ; le tour complet reste
disponible à la demande de l'utilisateur, joué dans l'application.
*(documentation.md §19/§22, D258, D1187)*

**Persona** (`persona:`) — Un lecteur type, un par groupe
d'utilisateurs, dont les scénarios sont des fonctionnalités de bout en
bout, appuyés sur les wizards ; déclaré dans le groupe de `groups.yml`
— un prénom fictif (`name:`), un rôle (`role:`, D1790), et une description qui, à défaut, est
celle du groupe. *(D1127/D1130, D1200)*

**Picker** (`picker.*`) — La famille des feuilles qui choisissent un
objet : un enregistrement, une image, un fichier, une couleur.
*(D470, D473)*

**Pile** — Les surfaces ouvertes l'une sur l'autre : toute surface
s'ouvre au-dessus de celles qui l'ont appelée, et les contextes
s'empilent avec elles. *(D535, D553)*

**Plage** (`range of`) — Deux valeurs du même type, la première
inférieure ou égale à la seconde ; l'une peut manquer. La jauge est une
plage. *Ex. : `range of integer`.* *(D497–D498)*

**Planche** — Le mode opératoire imprimable : une page A4 paysage — le
titre, les étapes numérotées, une capture par étape, le contrôle
entouré ; la forme condensée d'un scénario de persona, une à trois
planches synthétiques qui montrent un enchaînement d'écrans et
d'actions, dessinées step par step depuis le wizard. Dans un `viewer`, la planche est aussi la mosaïque de vignettes d'une
collection, `viewer[mosaic]`. *(D1129, D1188 ; D478, D480)*

**Plan de reprise** — Dans une migration de version, la suite des
opérations par lesquelles le moteur porte les données de l'instance en
service vers une nouvelle instance, créée à côté, quand leurs deux
facettes de stockage diffèrent, ou quand la version porte des règles de
transformation. *(D1974, D2138, D2145)*

**Position de repli** — L'état sûr auquel l'application peut toujours
revenir après un arrêt brutal, sans que cette garantie coûte en
performance : une migration ou une reprise interrompue laisse la base
dans l'état précédent, et le redémarrage s'appuie sur l'estampille. Ce
qu'un arrêt brutal a laissé en construction est supprimé au
redémarrage. *(D9, D93, D1041, D2134, D2154)*

**Position de sécurité** — La conduite du moteur quand un système tiers
fait défaut : la page de maintenance pour un connecteur clé, le résultat
de remplacement pour les autres, et l'alerte à l'administrateur. Le
moteur prend la même position à l'arrêt de l'application.
*(D625–D627, D2135)*

**Possesseur** (`owner`) — L'enregistrement qui possède une
composition ; l'enfant l'atteint par `owner`. *Ex. : `owner.km_initial`.*
*(D760–D761)*

**Post-zone** — La partie qui suit la zone de saisie d'un champ : la
devise, le `%`, une unité, une icône. *(D265, D271)*

**Préproduction** (`preproduction`) — Le statut d'une version en passe
d'être homologuée, entre `beta` et `production`, et l'environnement que
ce statut nomme. La version y fonctionne en sandbox, sur une copie de
la base de production, et se lance par son numéro. Elle garde son
`from:`, retiré seulement à la promotion en production, et se recharge
comme une beta. Le statut est facultatif.
*(D2219, D2237, D2238, D2240)*

**Procédure** (`procedure`) — Une fiche du guide d'exploitation : quand
et qui, le geste ou la commande, ce qui se passe, ce qui est tracé, ce
qui peut mal tourner et la position de sécurité ; treize fiches, la
promotion, la sauvegarde, la restauration, la rotation… Une trace
codifiée y renvoie par `procedure:`. Jamais une opération. *(D1450,
D1464, D1750)*

**Profil**  Une déclaration nommée, dans
`syncytium.yml`, sous `confidentiality:`, que les champs citent par
son nom au lieu de répéter leur niveau et leurs groupes ; jamais nommé
`public`, `protected` ou `private`, les noms des niveaux.
*Ex. : `confidentiality: financier`.* *(D885, D1536, D1798, D1799)*

**Promotion** — Le passage d'un enregistrement au niveau suivant de sa
hiérarchie d'héritage, son identité gardée : le tiers devient client à sa
première commande. Voir État hiérarchique. *(D145, D355)*

**Promotion d'une version** — Le passage d'une version d'un statut au
suivant, de `beta` vers `preproduction` ou vers `production`, de
`preproduction` vers `production` : un geste de fichier, le dossier
de la version déplacé. *(D344, D345, D2238)*

**Propriété** — Une clé portée par un élément de la configuration, qui
en règle un aspect : `type:`, `label:`, `required:`, `formula:` sur un
champ ; `identity:`, `history:` sur une entité. *(D364, D391)*

**Provenance** — La carte d'identité d'origine d'une donnée reprise :
de quel système, quand, sous quelle clé. Un fait qui ne bouge plus.
*(D178)*

**Publipostage** — Le mode du `paragraph` qui mêle un texte et les
valeurs d'un enregistrement, la lettre au client : mustache pour les
valeurs, markdown pour la forme. *(D559–D562)*

**Scénario d'utilisation** (`scenarios:`) — Une fonctionnalité de bout
en bout vécue par un persona : un but, une fréquence, des étapes,
chacune reliée à un écran ou à une opération par un lien vers son
adresse, paramétrée au besoin (filtrer une liste, affecter des valeurs)
; généré depuis un wizard, ou écrit par le concepteur dans
`documentation.yml` de la version — un nom, un `title:` et une
`description:` qui référence son Markdown, par langue. Trois formes :
lue (le chapitre), vécue (le wizard), imprimée (la planche).
*Ex. : `scenarios: { foyer: { virement: { title: Faire un virement,
description: ~{…/virement.md} } } }`.* *(D1127/D1130, D1201–D1205)*

**Reverse proxy** — Le serveur placé en amont de l'application : il
reçoit les requêtes du navigateur, en HTTPS, et les transmet au moteur,
qui ne porte pas lui-même le HTTPS. Il y en a un partout. Sur une
installation industrielle existante, l'équipe d'administration
l'assure ; sur un poste informatique domestique, Syncytium l'installe
et le démarre (`proxy: embedded`, la valeur par défaut ; `proxy: external`
quand un autre l'assure) : c'est une fonctionnalité optionnelle, et le certificat
auto-signé de Syncytium y sert, à défaut d'un autre. Le journal d'accès
y reste. *(D919, D925, D2154–D2156)*

**Rétention d'une donnée personnelle** — La durée d'une fiche sans
mouvement ni mise à jour, au-delà de laquelle les informations
personnelles ne sont pas à conserver ; la règle de `rgpd.anonymize`
l'écrit, le registre des traitements la lit. *Ex. : l'entrepôt anonymise
les contacts des tiers inactifs depuis trois ans.* *(D1328, D1334,
D1812)*

**Rétention des fichiers** (`cleanup.yml`) — Les règles qui
suppriment, dans un dossier, les fichiers d'un pattern au-delà d'une
durée ou d'un nombre : le journal, les watchers. Le détail des passages
d'une reprise n'en relève pas : `retention:`, sous `mirror:`, le règle.
*(D1070–D1076, D1892)*

**Rétention d'une version** (`retention:`, au fichier de
l'environnement) — La durée pendant laquelle la version antérieure est
conservée après la bascule d'une migration de version, pour permettre
d'y revenir par la restauration. Par défaut, sept jours. Au terme de la
rétention, elle est supprimée. *(D675, D2136, D2137)*

**Rétro-conception** (`syncytium retro`) — Le troisième usage du chapitre de la migration,
à côté de la reprise et de la migration de version : un outil de
Syncytium analyse le modèle de données d'une application existante et
construit le méta-modèle, la configuration d'accès à l'application si
elle se déduit, et les écrans par défaut. C'est une forme de
rétro-ingénierie : le modèle obtenu permet de lancer Syncytium sans une
première analyse trop lourde. Les opérations, les règles et les droits
restent à écrire : reporter ce qui fait un métier est le travail du
concepteur. Aucune donnée ne migre : Syncytium se pose sur le modèle
existant, puis prend le relais de l'application. Le retour à
l'application d'origine reste possible : sans perte si rien n'a été
modifié, avec une perte minimale sinon. L'outil lit le schéma de la
base et ses données. Pendant la vie commune, l'application d'origine
continue d'écrire ; ce qui est propre à Syncytium vit dans un storage à
part, et pour revenir, l'arrêt de Syncytium suffit. Elle se manie avec
précaution : Syncytium ne connaît pas toutes les règles de gestion de
l'application d'origine. La commande
`syncytium retro monapp.yml` la lance ; son fichier porte la connexion à
la base à analyser, les propriétés et les accès, le dossier racine ; il
ne sert qu'à cette construction, et ne se versionne pas.
*(D1907, D1908, D2025–D2031, D2107–D2124)*

**Processus de migration** — Une entrée de `migration.yml` : la base
d'origine, les sources, les règles, le mode, les opérations périodiques.
Le fichier
décrit et nomme les processus. Chacun a un connecteur d'origine, et un
même connecteur peut apparaître dans plusieurs processus. Ils
s'exécutent dans l'ordre alphabétique de leurs noms.
*(D662, D1888, D2058)*

**Purge** — L'effacement réel d'un enregistrement, le droit du RGPD,
distinct de l'inactivation ; un acte de l'administrateur. *(D137)*

**Rapport de migration de version** — Ce que la migration de version
relève avant la bascule. Il porte le contrôle de la bijection des règles
d'`exchange/` — l'aller puis le retour, sur chaque enregistrement
migré, comparés à l'original : une règle qui ne conserve pas les
données y est signalée. Un écart demande une lecture et une validation
du concepteur pour basculer. *(D1993, D1994)*

**Rapport des non-conformités** (`report`) — La liste de ce qui ne
respecte plus une règle de lien — le filtre a changé, la donnée a
dérivé. Produit à la demande, à la migration ou en continu, adressé à
qui de droit. Ce rapport permet également de couvrir les modifications directes à la base de données par un outil tiers sans passer par Syncytiium. *(D395/D406)*

**Rapport général d'une migration** — Le rapport qui référence le nombre
d'anomalies par règle, sans les reprendre. Ses indicateurs donnent au
concepteur ou aux administrateurs une vision globale de l'état de santé
de la migration. Il se lit toujours dans la vue des migrations ; le
processus qui déclare `report:` l'envoie aussi à ses destinataires. Les
anomalies elles-mêmes vont au rapport de chaque règle et de chaque
entité source. *(D929, D2078, D2106)*

**Registre des versions** — La mémoire que le moteur garde des versions
qu'il a essayées, dans chaque environnement : l'issue de l'ingestion et
sa cause, le statut ingéré, l'empreinte du dossier. Sa clé est
l'environnement et le numéro de la version. Une version en erreur n'est
pas réessayée sans un incrément du build. *(D326, D344, D920, D927)*

**Registre des traitements** — La documentation générée, jamais rédigée,
qui liste les traitements au sens du RGPD, groupés par module soumis :
une ligne par traitement, une suite comptant pour un, avec le
responsable, la base légale, la finalité, les champs marqués, leur
confidentialité, leur rétention, leurs connecteurs sortants. Ce que le
modèle ne dit pas, le bloc `rgpd:` l'écrit, à quatre niveaux — les
settings du projet, du module, de l'entité, et le traitement —, le plus
proche l'emportant : `controller`, un groupe ; `legal`, six valeurs
fermées ; `purpose`, par langue ; `contact` ; `dpo`. Une propriété
absente partout est « non précisée ». *(D698, D1317–D1329, D1809)*

**Réactivation** — Le retour d'un enregistrement inactif parmi les
actifs : un acte exceptionnel de l'administrateur, sous contrôle de
collision des clés. *(D140, D903)*

**Recharge** (`reload`) — La réinitialisation, à la demande, des
données d'une version `beta` ou `preproduction` : la base de l'origine
est recopiée dans
la sandbox, migrée sauf `migrate: false`, et les clés tournent. Un
geste de l'administrateur ; une version en `production` ne se recharge
pas. *(D922, D2164, D2168, D2240)*

**Recherche** (`searchable`) — La manière dont un champ se cherche :
exacte (`strict`), tolérante aux accents (`normalized`), aux fautes de
frappe (`similarity[0.8]`), par plage (`range`) — ou pas du tout
(l'absence). *(D367/D371)*

**Recherche générale** (`global_key:`) — Un écran de recherche pour
toute l'application. Il s'ouvre de la page d'accueil et du « ? », avec
les mêmes résultats. On y saisit le nom d'un client, un numéro de
facture ou une question, et l'on arrive aux enregistrements qui y
répondent, triés par pertinence, chacun dans un widget avec son taux
de correspondance ; sans enregistrement qui réponde, la recherche
s'étend à la documentation. Une entité y entre par `global_key:` :
chaque clé donne un champ ou un gabarit, cherché à l'identique, ou lui
associe un mode par `searchable:`. La recherche s'appuie aussi sur les
champs `searchable:`, sur le `title:` des entités et, par similarité,
sur le `hint:` et la `description:` des entités, des champs et des
opérations
auxquels l'utilisateur a accès. À ne pas confondre avec la recherche
d'une liste, limitée à son entité.
*Ex. : `global_key: siret`.*
*(D2206, D2218, D2220, D2223, D2225 à D2229, D2233 ; D226, D1371)*

**Recherche mutualisée** (`mutualizable[nom]`) — Une boîte de recherche
partagée par plusieurs champs : on y tape une fois, elle cherche
partout où elle est branchée. *Ex. : `searchable: mutualizable[who]`
sur le nom et le prénom.* *(D367)*

**Réglage** (`settings.yml`, `settings:`) — Toute valeur ou tout statut
par défaut de Syncytium se surcharge dans les settings — les types et
leurs défauts, `normalize:`, `reset:`, `history:`… — en
cascade : la version, le module, l'entité, le champ ; le plus proche
l'emporte. *(D359/D1175)*

**Référence** — Lien vers un
enregistrement d'une autre entité. Celui qui pointe porte le champ ;
celui qui est pointé y accède en retour, sans rien déclarer (notion de parent-enfant). 
Le parent déclare le lien vers l'enregistrement d'une autre entité pour marquer un lien fort.
Dans Syncytium, la navigation entre le parent et l'enfant est conservée et permet depuis l'enfant d'accéder à son ou ses parents sans déclaration complémentaire.
*Ex. : `advisor: hr.employee`.* *(D394/D396)*

**Référence de fichier** (`~{…}`) — L'écriture qui cite un fichier, ou
un pattern de fichiers, à la place d'une valeur.
*Ex. : `fields: ~{fields.yml}`.* *(D956)*

**Référence nommée** (`TABLE[NOM].colonne`) — À la source d'une
migration, quand la même entité est référencée plusieurs fois, le nom
entre crochets lie les colonnes d'une même référence ; la référence
unique garde la forme `TABLE.colonne` ; `A.colonne or B.colonne` vise
l'une de deux entités, la première qui correspond. *Ex. :
`NOKTCODPF: ARTICLE[PRODUIT].ARKTCODART`.* *(D995–D996)*

**Release-notes** (`release_notes:`) — Le cadre des évolutions
apportées par une version, porté par `version.yml`. L'historique
complet s'assemble par concaténation des release-notes des versions
antérieures jusqu'à la courante — pas de fichier unique à maintenir.
*(D808, D2177)*

**Renommage** (`from:`) — Le changement de nom d'un champ, d'une entité
ou d'un module d'une version à l'autre. L'élément renommé dit son ancien
nom par `from: <ancien nom>`, dans le modèle : ses données suivent, et
l'API des versions antérieures continue de servir l'ancien nom. Sans
précision, l'ancien nom se lit dans la dernière version connue ;
`from: <ancien nom>@<version>` l'écrit, et une version écrite qui n'est
pas la dernière connue est une erreur d'ingestion. Écrire le numéro de
version est préconisé : un renommage oublié est refusé à la version
suivante, il ne se rejoue pas. Le numéro s'écrit sans `v` :
`from: abrege@1.0.0.0`. *(D651, D1111, D1984–D1987)*

**Réplication** (`replication:`) — La copie des données de la production
active vers la passive ; `differential` ne transmet que les écarts.
*(D724–D725, D1534)*

**Reprise des données** — La **migration** dont l'origine est une source,
un système précédent. Le concepteur la déclare sous `migrations:` : la
source décrite, lue ou ignorée colonne par colonne, les règles du
**mapping** et leurs destinataires. Les cas la rangent dans un dossier
`migration/`, décrite dans `migration.yml` ; le module interne `_migration`
la porte. Le chapitre 4 du dictionnaire de la donnée en a le nom.
*(D1030–D1080, D1259, D1882, D1883)*

**Ressources** (`resources/`) — Le dossier des images de la
description : logos, icônes, fonds. Une ressource peut être également un fichier binaire, word, excel, ... En fait, cela représente tout fichier complémentaire utile au bon fonctionnement du projet (Ex : cas de fichiers modèles pour PDF, Word, Excel, ...).
Le dossier est **versionné** — il vit dans la version, déclaré par
`version.yml` (« un jeu d'icônes, des templates de fichiers…
dépendent de la version d'exécution »). Il existe aussi à la racine du
projet, pour les invariants, et dans un module, pour ce qui lui est
attaché (D1529, D1530). La fiche d'une ressource :
`name`, `description`, `file`, `credit:` — le crédit des éléments
tiers, par courtoisie. Toute image et toute icône passe par les
ressources : la configuration cite l'identifiant de la ressource,
`icon: bronze`, et la ressource représente le fichier. Hors de
l'affichage standard, la ressource décrit sa dimension par format
d'écran. *(D346, amendé par D803 ; D1625, D1627)*

**Restauration** — Le retour d'un enregistrement à un instantané de son
historique : par l'administrateur seul, sous condition, tracée ; elle est
elle-même une modification, historisée. La restauration d'une **version**,
après une bascule, fait pointer Syncytium vers l'instance de la version
antérieure et vers la version ingérée correspondante : son coût est
infime, mais les données traitées depuis la bascule sont perdues.
L'administrateur déplace ensuite le dossier de la version quittée vers
`forbidden/` : sans ce geste, le moteur y retournerait. La restauration
d'une **instance**, depuis une sauvegarde, est une commande, hors de
l'application : l'application restaurée a sa propre vie.
*(D171, D678, D728, D751, D2136, D2194)*

**Résumé** (`summary:`) — L'enregistrement en bref, petit par principe :
il se déploie depuis une référence. Il n'existe que déclaré.
*(D201, D215)*

**Rotation des clés** (`syncytium rotate`) — Le rechiffrement, sous la
clé courante, de tout ce que l'instance tient chiffré : le fichier des
variables, les champs des types chiffrants, les fichiers de détail des
passages (D2171). Déclenchée à chaque
restauration, à la copie d'une origine dans la sandbox d'une beta, par
la commande, et pour
changer d'algorithme : c'est le seul geste qui rechiffre ou rehache.
*(D730, D915, D916)*

**Sandbox** — L'environnement fermé où une version `beta` ou
`preproduction` fonctionne : celui que son statut désigne, le staging
pour les betas des cas. La beta y
a sa propre base, copiée d'office au dépôt depuis son origine : la
dernière version en production, ou la version que `from:` nomme par son
seul numéro ; sans origine, Syncytium crée le modèle. La copie est migrée, sauf si `version.yml` écrit
`migrate: false` : les règles de migration ascendantes délivrent alors
les données dans la forme de la beta. Il n'y a pas de statut ni de
dossier `sandbox`. La mise en service d'une version en préproduction
suit celle d'une beta : la base de son origine y est copiée de neuf.
*(D907, D2164–D2168, D2171, D2238, D2247)*

**Santé** — Le tableau de bord de l'état de l'instance, accueil de
l'administrateur, tenu en temps réel et servi aussi par l'API : la
disponibilité et la charge d'abord, puis les connecteurs et le passif,
les passages de la nuit, les erreurs, les CVE à traiter, les
sauvegardes, les tickets. *(D731, D732, D1452, D1453)*

**Satellite** — Une feuille qui en sert une autre : la calculatrice d'un
nombre, la jauge, le curseur. Elle se choisit par `component:`.
*(D272, D461)*

**Sauvegarde** (`backup:`) — La copie datée d'une instance entière, sa
base, ses fichiers et sa configuration, vers une destination où elle
est gardée un temps. Elle se restaure hors de l'application, par une
commande ; l'application restaurée a sa propre vie. *(D727–D729,
D751)*

**Secret** (`*`) — Une valeur confidentielle dont l'application a
besoin : un mot de passe de connecteur, une clé d'API, la clé d'un type
chiffrant. La clé de configuration marquée `*` référence une variable ;
la variable vit chiffrée dans le fichier des variables, jamais
versionné ; la valeur en clair ne vit qu'en mémoire. Une valeur laissée
en clair est repérée par une compétence du projet avant le dépôt, et
refusée par le moteur au démarrage. *(D603, D707, D902, D944, D2155)*

**Session** — Le temps pendant lequel un utilisateur connecté agit sans
se ré-authentifier : `duration`, l'inactivité au glissement, et `limit`,
la borne absolue, des paramètres du connecteur d'authentification, avec
le verrouillage et l'invitation du compte local. La session de
l'interface voyage dans un cookie inaccessible au script ; l'API n'a pas
de session, chaque requête porte sa preuve. Elle ne fige jamais des
droits : ils se vérifient au début de chaque acte. *(D693, D694, D917,
D1801, D1805)*

**Sévérité** (`severity:`) — Ce que fait une validation en échec :
`error`, le défaut, bloque ; `confirm` demande une confirmation, tracée ;
`info` signale sans bloquer. *(D157, D1559)*

**Select** (`.select(…)`) — La table de correspondance en ligne : la valeur
porte son `select`, qui nomme ses cas ; le cas `"..."` prend toutes les autres
valeurs, et sans lui une valeur hors des cas est rejetée. Sur un énuméré, les
cas doivent être complets. *Ex. : `type.select(thermique: "litres", electrique: "kWh")`.*
*(D584, D1002, D1569)*

**Signature d'un type** — Ce que le langage peut faire des valeurs d'un
type : sa conversion, ses opérateurs, ses comparateurs, son `select`, ses
fonctions. *(D579–D584)*

**Sécurité (les droits et la sécurité)** — Par construction : les droits
vivent au modèle — la confidentialité au champ, l'audience à la ligne, les
droits d'action à l'entité, le degré au groupe et à l'opération —, le moteur
applique ce que la configuration déclare, et ce qu'il enregistre dit qui a
lu, écrit ou refusé. Le chapitre 7 de la documentation. *(P8, D1784,
D1824)*

**Socle** — Ce que Syncytium fournit sans que le concepteur l'écrive :
le moteur, ses types, ses composants, ses hooks, ses modules internes, ses
défauts. *(D1175)*

**Socle commun (des connecteurs)** — Ce que toute classe de connecteur
implémente et porte, quelle que soit sa famille : sept méthodes,
`initialize`, `release`, `connect`, `disconnect`, `ping`, `onerror`,
`describe` ; des propriétés minimales, `connection`, `pool`, `retry`,
`timeout`, `onerror`, `every`, `rgpd.countries` ; une position de
sécurité, la page de maintenance ou le mock. *(D621–D627, D1712, D1713)*

**Storage** (`storage`, une famille de connecteurs) — Le lien entre
les données manipulées par Syncytium, leur manipulation, son
optimisation et le stockage physique. Il traite l'unitaire et la masse ;
son traitement est bijectif, standardisé, harmonisé, extensible par le
format pivot — les types élémentaires, dans lesquels tout type
Syncytium se décline (D1298). Il s'auto-décrit : ses règles de transcription des types vers la base ou
la zone de stockage, rendues par son `describe(model)` — les tables,
les colonnes, les clés, les index, les partitions ; `get_instance()`
lit la base et rend un modèle à l'image du méta-modèle (D1299). Il influe sur le hook de
type, à qui il dit ce qu'il attend. La classe `memory` tient la base en mémoire seule — la base miroir
d'une reprise, ou l'application de démonstration, avec un ratio
d'espace, rien sur le disque. *(D629, D680–D684, D1045, D1294–D1297,
D1507–D1508)*

**Style** — Des couleurs ou des mises en forme, proposées par le socle
(« au même titre que les composants graphiques, Syncytium propose un
ou plusieurs styles »), parmi lesquelles le concepteur et les
utilisateurs choisissent. Le socle impose l'affichage de ses
composants graphiques ; le style ne le change pas, et n'est pas un
hook. Les styles se déclinent pour un thème. *(D752, D1672)*

**Supervision des tâches** — L'écran du module d'administration où
l'administrateur suit la file des tâches et agit sur elle : annuler,
reporter, reprioriser, relancer ; tout annuler, tout mettre en pause,
tout relancer ; invalider un résultat gardé. Chaque action y porte un
motif. *(D56, D57, D60–D62)*

**Surface** — Un écran généré et nommé, que le menu adresse : la liste,
le formulaire, le résumé, le widget, le wizard, le tableau de bord, le
template, le chat. Elle se déclare dans le bloc `gui:` de l'entité, le
tableau de bord au module. *(D437, D456, D1639)*

**Tâche** (`task`) — L'exécution d'une opération, suite à un
déclencheur. Toute exécution passe par la
file, non bloquante, avec son état, sa progression et son résultat,
retenu une durée réglée ; `mode:` la déclare synchrone, l'interface en
pause, asynchrone, enregistrée, ou différée, `await[…]`. La relance est
au déclencheur pour une opération `repeatable`, à l'administrateur pour
tout. *(D53–D55, D436, D1748)*

**Table des clés d'origine** — Ce que le module `_migration` garde de
chaque ligne d'une source : sa clé, sa partition, un hash, le statut
de son dernier traitement — jamais la clé de destination. *(D1047–D1050)*

**Tableau de bord** (`dashboards:`) — Un écran de synthèse d'un module,
ses widgets et ses graphiques, que le menu adresse ; le concepteur le
compose, l'utilisateur peut avoir le sien. *Ex. : `link: banque[accueil]`.*
*(D439, D554)*

**Technicien** — Le consommateur des API, dans une partie tierce
(D334) : un compte technique (D28), qui lit la documentation du
développeur aux versions publiées. *(D1148 — le rôle s'appelait
« technicien tiers » ; celui qui écrit la description est le
concepteur.)*

**Télémétrie** — Tous compteurs, journaux ou rapports visant à assurer la stabilité du projet (fonctionnement, migration, sécurité, ...) et à apporter des conseils sur des optimisations à apporter tant en termes de développement interne qu'en usage pour les applications tierces. *(D38)*

**Template** (`templates:`) — Le patron d'un document généré, la
facture ou l'étiquette : un formulaire en lecture seule et une dimension
de page. À ne pas confondre avec le Gabarit, un texte à trous.
*(D250, D483, D564)*

**Traitement en masse** (`lot_size:`) — La lecture et l'écriture des données par
lots, plutôt que ligne à ligne. Le moteur le privilégie partout : il
réduit de façon drastique les temps d'exécution. Le contrat du storage
écrit par listes et lit au curseur ; un passage lit sa source par lots.
La taille du lot se paramètre : `1`, le traitement unitaire ; `-1`,
tout en une seule fois ; un nombre, la taille exploitable quand le
volume est trop grand pour un seul lot. Elle se déclare par entité, de
la source ou du modèle, par `lot_size:` : une entité aux champs
nombreux ou complexes demande des lots plus modestes. Sans la clé, tout
se traite en une seule fois. Un passage lit selon la taille de l'entité
source, et écrit selon celle de l'entité du modèle qui reçoit.
*(D688, D689, D2158–D2160, D2172, D2173, D2193)*

**Traitement (RGPD)** — Une opération ou une suite d'opérations —
un wizard, une action, un déclencheur — impliquant au moins un champ
`rgpd:`. L'entité qui porte le champ décrit le stockage de la donnée ;
le module qui porte une telle entité est soumis au RGPD ;
l'anonymisation et le nettoyage sont des traitements d'appui, tenus
par leur fréquence et leur règle. Le registre des traitements en fait
une ligne par traitement, avec son bloc `rgpd:` — le responsable
(`controller`, un groupe d'utilisateurs), la base légale (`legal`, à
valeurs fermées), la finalité (`purpose`) —, « non précisé » quand une propriété manque ; un projet sans champ
`rgpd:` n'est pas une anomalie, Syncytium ne décide pas de ce qui est
réglementaire. *(D1317–D1322)*

**Tri** (`sort`) — L'ordre naturel d'un type — alphabétique, numérique,
chronologique — réglable là où plusieurs ordres se défendent.
*Ex. : `sort: natural` — item2 avant item10.* *(D125/D380)*

**Thème** (`themes/`, `themes.yml`) — Une combinaison de styles,
assemblée et surchargée : la marque (la société, le logo —
`resources/`), les couleurs, les fontes. L'application en propose
plusieurs ; **l'utilisateur choisit le sien via son profil** (comme
sa langue) ; le thème est **un objet comme les autres, avec les
droits** (la confidentialité — le choix n'offre que le visible). Le
premier déclaré est le défaut.
*Ex. : `themes: [classic, dark, durand]`.* *(D63, D752–D755)*

**Type** (`type`) — Le contrat d'un champ : ce qu'il accepte, comment
il se stocke, s'affiche et se cherche. Le nom suffit — un type du
catalogue (simple, référence ou composé - hook inclus) ou un type personnalisé (ensemble de propriétés communes à plusieurs champs).
*(D408)*

**Type élémentaire** (le format pivot) — Un des composants
élémentaires du stockage : booléen, entier, long, décimal, texte… avec
ses propriétés génériques (la longueur d'un texte, les bornes d'un
entier). Tout type Syncytium se décline en un type élémentaire ou en
une liste nommée de types élémentaires ; le storage ne convertit que
ceux-là, ce qui fait l'extensibilité du modèle. *(D1298)*

**Type personnalisé** — Description commune d'un type et de ses propriétés tel qu'il puisse être réutilisable sur plusieurs champs de l'application.
Il porte aussi les facettes de sens — `rgpd:`, la confidentialité — dont
ses champs héritent (D1178), et chaque type de l'application a son entrée
au glossaire de la documentation générée : le vocabulaire du métier
(D1179).
*Ex. : `progression` = `integer[0..100]` + la jauge « fuel » →
`avancement: progression` ; `nom: { type: text[..40], rgpd: personal }` →
`nom: nom`.* *(D359, D1178–D1179)*

**Type court** — L'écriture minimale d'un champ : le type seul, tout au défaut.
*Ex. : `notes: text` ; `customer: customer`.* *(D356)*

**UUID** (`uuid`) — Identifiant universel unique. Le type sert les
identifiants venus de systèmes tiers ; l'identité technique interne,
elle, n'est jamais déclarée dans la configuration.
*Ex. : `external_id: uuid`.* *(D419)*

**Validation** (`validation`) — Les règles de refus : sur le champ (sa
valeur) ou sur l'entité (la cohérence de l'enregistrement). Toute règle
enfreinte refuse et trace. *Ex. : `- end_date >= start_date`.*
*(D364/D404)*

**Version (de description)** — Identifiant numérique décrivant la version de la configuration d'une application (x.y.z.w).
Les nombres permettent de trier par ordre croissant les différentes versions d'une application.
Chaque version peut avoir l'un des 5 statuts : bêta, préproduction, production, dépréciée, interdite.
Le fait de déposer une version, nous considérons que la version est publiée. *(D324/D340)*
Dans la configuration, chaque version fera l'objet d'une entrée et cette entrée est un sous-dossier de l'application. Chaque sous-dossier reprend alors tous les éléments nécessaires au bon fonctionnement de l'application.
*Ex. : le dossier `v1.0.0.1/`, et son `version.yml`.* *(D322)*

**Vignette, visionneuse** — La vignette est l'image réduite d'un fichier,
en cellule ou en place. La visionneuse l'ouvre en grand, au clic.
*(D286, D293, D389)*

**Visages de l'entité** (`label`, `image`) — La manière dont un
enregistrement se présente : son visage texte (le gabarit `label:`) et
son image, servis partout — de la liste déroulante au widget ; `title:`
est, lui, le nom d'usage de l'entité par langue (D1120).
*Ex. : `label: "{code} — {company_name}"` ; `image: logo`.*
*(D397/D386/D465, D803, D1120)*

**Volets d'une règle d'`exchange/`** — Les deux sens d'une règle de
migration de version. **L'ascendant**, son `fields:` : le modèle de
données reflète la dernière version en production, et l'ascendant permet
de basculer, ou de fournir des données sans que le modèle soit encore
basculé — une beta servie sans que son modèle soit déployé. **Le
descendant**, le bloc `reverse:` de la même règle : de la nouvelle
version vers une ancienne. Le concepteur ne l'écrit que là où le moteur
ne le dérive pas. *(D11, D91, D1883, D1992, D1996, D1997)*

**Vue dérivée** (`association with … if …`) — Une liste calculée par
une condition, jamais stockée : on la lit ; pour la changer, on change
la donnée qui la fonde.
*Ex. : `orders: association with order if order.customer = me` — les
commandes de ce client.* *(D405)*

**Widget** (`widgets:`) — La petite surface autonome, à deux usages : la
carte d'un enregistrement, quand une liste s'affiche en widgets, et la
synthèse, avec ses compteurs, ses sommes et ses graphiques. La page
d'accueil et le tableau de bord en rassemblent.
*(D202, D247, D492, D1639)*

**Wizard** — Le parcours guidé : des étapes, des transitions, une
transaction à la sortie. *(D230)*

