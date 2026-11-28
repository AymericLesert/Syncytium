# Syncytium — comment ce projet se travaille avec Claude

Syncytium est en **phase de conception** : aucun code tant que tout n'est pas
validé (D313–D314). Le travail est une conversation point par point entre
l'auteur, qui arbitre, et Claude, qui propose, consigne et met en forme.

## Le registre

- `docs/conception.md` est la **seule source canonique** : la table des
  décisions `| Dnnnn | … |` (le numéro suit le dernier), le narratif §3.2c
  (le paragraphe d'une décision s'écrit à la fin de la section, avant le
  titre du § 3.3, D1868), le journal daté, § 11 (le plus récent en tête : une
  entrée nouvelle s'écrit sous le titre de la section, D1866).
- **Chaque arbitrage de l'auteur est une décision** : ses mots sont cités
  **verbatim** entre « … » dans la décision ; ce que Claude ajoute est marqué
  *ma lecture* / *en proposition* jusqu'à validation. On ne réécrit jamais les
  mots de l'auteur, ni l'histoire du registre (le seul renommage global,
  D1148, a été demandé par lui).
- **Une décision = un commit, poussé.** Message en français, ligne de titre
  `Dnnnn — ce qui est décidé`, puis le trailer d'attribution du modèle
  courant. Branche de travail `feature/documentation` ; `develop` reçoit les PR
  en squash, `main` les publications. Le reset --hard et le push --force sont
  refusés : les laisser à l'auteur.

## Les artefacts

- `docs/` : la documentation. Un chapitre réorganisé vit dans
  `docs/syncytium/<nn>-<chapitre>/`, préfixé du numéro du chapitre (D1591) ;
  un chapitre qui ne l'est pas encore vit dans son artefact préparatoire,
  `docs/<nom>.md`. La table « L'avancement des quinze chapitres » de
  `docs/README.md` dit où vit chaque chapitre (D1864). Les deux sont
  **vivants** : une décision qui touche un élément se reporte là où
  l'élément est décrit, le fichier du chapitre ou l'artefact ; les principes
  de la génération de la documentation vont dans `docs/documentation.md`.
  **Dans un chapitre, chaque fichier est préfixé de son rang dans la table
  des matières**, `02-declaration.md`, le README sans préfixe (D1738) ;
  `docs/README.md` tient l'arborescence et l'avancement ;
  `python tools/links.py docs usecases README.md` vérifie les renvois.
- `usecases/<n>_<nom>.md` : la maison de chaque cas (1 tiny, 2 enquête,
  3 véhicule, 4 banque, 5 entrepôt — les cinq seuls, D1518) ; une décision qui touche un
  cas s'y reporte (le cas 5 en particulier). `examples/<n>_<nom>/` ne
  contient que la configuration — jamais un fichier libre (D1082).
- `docs/documentation.md` porte le plan du chantier en cours (le contexte,
  partie 5 : dix rangs) et la matrice composants × documentations ; chaque
  rang remplit la colonne de sa documentation dans les artefacts.

## Le vocabulaire

- **le concepteur** écrit la configuration ; **le technicien** consomme les
  API (D1148) ; les degrés : `reader`, `user`, `manager`, `administrator`.
- La structure de la configuration est en anglais, la sémantique métier dans
  la langue du modèle (D335) ; les documents et les échanges sont en français.

## L'écriture de la configuration (exemples)

- YAML, lignes de 120 caractères au plus (D1097) ; avant chaque clé une
  courte intro (sa nature), puis son apport si non trivial ; commentaire
  collé à la clé, ligne vide entre deux clés (D1084) ; aucune référence de
  décision ni d'histoire du cas dans la configuration (D1085).
- Ce que la documentation doit porter s'écrit en propriété
  (`description:`, `hint:`, `title:`), jamais en commentaire (D1100).
- Toute référence de fichier s'écrit `~{…}` (D956) ; un fichier qu'aucune
  clé ne cite est un orphelin.
- Vérifier chaque réécriture par comparaison YAML (contenu inchangé) et par
  le traceur d'orphelins : `python tools/orphans.py examples/<cas>` (D1240 —
  il suit les `~{…}`, vérifie le YAML et les 120 caractères, liste les
  orphelins).

## L'écriture de la documentation (`docs/`, le rang 10)

- **Didactique, illustrée d'exemples, en phrases courtes** (D1542 ; D1515 :
  « didactique, lisible et concise … sans oublier de présenter toutes les
  options que nous avons vues ») : chaque notion s'explique avant de se
  nommer, chaque règle a son exemple — en YAML quand la configuration est
  en jeu, pris dans un cas du dépôt de préférence —, une idée par phrase ;
  **des listes à puces** quand le texte décrit une liste d'actions ou de
  valeurs (D1544) ; **une illustration schématique** quand le paragraphe,
  la section ou le chapitre nécessite une vision schématique (D1835 ; en
  Mermaid, comme l'arbre des connecteurs, D1715 ; la largeur avant la
  hauteur, D1841 ; un arbre de décision en logigramme, vertical, les arcs à
  angle droit, D1842, D1844 : Début et Fin en terminateurs, les actions en
  rectangles, les décisions en losanges à Oui et Non, les commentaires
  reliés par un trait, un tracé sobre, D1847 ; **les logigrammes se
  dessinent par `tools/logigramme.py`**, D1848 : une description YAML dans
  `schemas/<nom>.yml` du chapitre, le SVG à côté, l'image dans le texte) ; **un exemple YAML suit les règles des cas d'exemple**
  ci-dessus (D1545) : l'introduction avant chaque clé, le commentaire
  collé à la clé, une ligne vide entre deux clés, aucune référence de
  décision dans l'exemple — les décisions se citent dans la prose qui
  l'entoure —, 120 caractères au plus ; un extrait d'un cas se copie tel
  quel ; `python tools/docyaml.py docs/syncytium` le vérifie.
- **Une introduction pose un contexte** (D2065) : au début d'un fichier
  ou d'une section, les phrases s'enchaînent, avec du liant et du
  rythme, avant les règles, les listes et les tables ; **les mots de
  l'auteur s'y reformulent**, ils ne se citent pas — pas de « le
  registre le dit : « … » » : le registre les garde, la décision se
  cite entre parenthèses. Les propos de l'auteur structurent l'échange ;
  la documentation les rend compréhensibles et les intègre dans le
  schéma d'ensemble, sans perdre le sens de ce qui a été arbitré : au
  moindre doute, une question ou une validation (D2068).
- **Chaque partie s'ouvre sur la définition de sa notion** (D1562) : en
  citation, la notion en gras, reprise du glossaire en phrases courtes,
  le renvoi au glossaire à sa suite ; une notion absente du glossaire y
  entre.
- **Chaque fichier porte un sommaire dans son introduction** (D1658) :
  `## Le sommaire`, avant le premier titre, les titres `##` et `###` du
  fichier en liens vers leurs ancres ; **le sommaire est une table des
  matières** (D1694, D1695) : le README d'un chapitre liste chaque
  fichier et ses sections `##` en titres liés, sans description.
- **Un chapitre se fait en trois temps** (D1521, D1543) : la lecture — l'audit
  par famille, les écarts arbitrés point par point —, la réorganisation —
  le découpage vérifié, l'historique sorti, les liens —, puis la
  **réécriture** dans la forme ci-dessus, à la fin du chapitre, pour une
  relecture rapide ; la table de `docs/README.md` note les trois.
- **À l'essai au chapitre 9 (D2128) : écrire d'abord, arbitrer sur le
  texte.** Le chapitre s'écrit entier, d'un trait, réorganisé et réécrit,
  avant toute lecture. Avec lui vient **une page des seuls vrais
  arbitrages** — les décisions qui se contredisent, les manques, les
  lectures jamais confirmées —, chacun par un exemple, deux ou trois
  réponses et la recommandation de Claude ; le reste se tranche d'après
  le registre et se marque *mien*, sans être soumis. L'auteur relit
  fichier par fichier, « Section N - ok » ou ses remarques. **Une
  décision par message de l'auteur**, chaque remarque citée mot pour
  mot ; l'accord d'une section se note à la table d'avancement.
  **Après la relecture de l'auteur, ses commentaires et ses
  compléments, le chapitre se réécrit ; l'auteur le relit pour le
  valider ; un lecteur tiers le lit en dernier** (D2131, D2133) ; la
  compétence `doc-coauthoring`, dans `.claude/skills/`, tient l'ordre
  des sept temps. **Les chapitres 1 à 8, faits dans les trois temps,
  sont repris du temps 4 au temps 7** (D2189) : la relecture de
  l'auteur, la réécriture, sa validation, le lecteur tiers.
- Un chapitre dit **ce qui est**, pas ce qui a été : l'historique reste au
  registre (D1822 — l'histoire est le récit du projet, `docs/histoire/`) ; les décisions sont citées entre parenthèses, elles
  renverront aux ADR.

## La manière

- **Un chapitre s'ouvre par une vision globale** (D1787) : les points ordonnés
  par le sujet du chapitre, en groupes, ce qui le quitte vers les autres
  chapitres ; la table « Les points de la lecture en cours » de
  `docs/README.md` les tient à chaque point (« à traiter », « présenté »,
  « clos (Dnnnn) »), le tableau de bord la lit. Dans le mode à l'essai, un
  point qui est un fichier y porte aussi sa lecture — « à lire », « en
  relecture », « relu », « réécrit », « validé » (D2150).
- Avancer **un point à la fois** ; présenter les lectures à confirmer, ne
  rien décider à la place de l'auteur ; quand il propose une « troisième
  voie », la consigner fidèlement.
- Ne pas alléger la charge de travail de soi-même ; ne pas relancer un sujet
  mis en attente (les questions de l'assistance, SEQUITUR) sans qu'il l'ouvre.
- À chaque pause : journal de pause dans le registre, la page du plan
  régénérée (`python tools/plan.py`, D1660), tout committé et poussé (le
  verbe est « committer », jamais « commettre »).
