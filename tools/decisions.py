"""Le graphe des amendements et la classification par famille des décisions du registre — l'outil de l'audit
avant le déplacement d'un chapitre (D1521), le calcul qui prépare les ADR (D1392 — le statut et les liens) et leurs
familles (D1516). Un outil de relecture du dépôt, pas du code du moteur (D313).

Usage :
  python tools/decisions.py docs/conception.md                 le résumé : les familles, les statuts, les liens
  python tools/decisions.py docs/conception.md --familles      la liste des décisions par famille, à relire
  python tools/decisions.py docs/conception.md --audit <famille>   l'audit d'un chapitre avant son déplacement
  python tools/decisions.py docs/conception.md --decision D1474    une décision : son statut, ses liens
  python tools/decisions.py docs/conception.md --json <fichier>    le calcul entier, pour les ADR (partie 2)

Ce que l'outil lit : chaque ligne `| Dnnnn | décision | justification |` de la table ; le titre en gras ; la
parenthèse qui suit le titre, où la décision nomme ce qu'elle amende, précise, étend, complète, clôt, retire ou
remplace (« (amende D756 ; précise D1515 — …) ») ; les artefacts que la ligne cite (« documentation.md §10 »).

Ce que l'outil déduit :
- le statut (D1392) : « remplacée » si une décision postérieure la retire, la remplace ou l'annule ; « amendée »
  si une décision postérieure l'amende, la revoit, la solde ou revient sur elle ; « acceptée » sinon ; et, à
  côté, la marque « une lecture à confirmer » quand la ligne porte « ma lecture », « à confirmer » ou « en
  proposition », hors des citations entre « … » (D1584) — levée quand une décision postérieure la confirme ou
  la valide (D1582) ;
- les liens : amende → amendée par ; confirme/valide → confirmée par ;
  précise/étend/complète/exécute/généralise → précisée par ;
  clôt → close par ; résout Qn ;
- la famille (D1516) : celle de l'artefact que la ligne cite le plus souvent ; à défaut, la section du registre
  qu'elle cite (« Voir §8.6 ») ; à défaut, des mots du titre, puis du texte ; à défaut, la plage du domaine
  (§1.2 : D333–D346, D347–D419, D420–D436, D437–D569, D570–D601) ; à défaut, « methode ». La classification est scriptée puis relue (D1516) : la liste par famille sert la relecture.

L'audit d'une famille (D1521), avant le déplacement de son chapitre : les décisions de la famille amendées ou
remplacées, à confronter au texte des artefacts ; celles que les artefacts de la famille ne citent pas, à vérifier ;
celles qui portent une lecture à confirmer ; les marques « en proposition » des artefacts, avec leur ligne.
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

# Les familles (D1516 — les thèmes des artefacts) : le nom, le titre, les artefacts de docs/ qui les portent.
FAMILLES = {
    "modele": ("le modèle et les types", ["entity.md", "types.md"]),
    "surfaces": ("les surfaces et les composants", ["composants.md"]),
    "securite": ("les droits et la sécurité", ["rights.md", "security.md"]),
    "hooks": ("les hooks", ["hooks.md"]),
    "connecteurs": ("les connecteurs", ["connectors.md"]),
    "operations": ("les opérations", []),  # le chapitre 6 (D1675) — hooks.md, §3, jusqu'à la distribution
    "reprise": ("la migration", ["mapping.md", "migration.md"]),  # le chapitre 8 (D2024) — dissous, les noms gardés
    "administration": ("l'administration et l'exploitation", ["administration.md"]),  # le chapitre 10 — dissous, le nom gardé
    "moteur": ("le fonctionnement du moteur", []),  # le chapitre 9 (D1784–D1785) — la famille constituée par D2129
    "telemetrie": ("la télémétrie", ["telemetry.md"]),
    "configuration": ("la configuration et son écriture", ["configuration.md"]),
    "documentation": ("la documentation", ["documentation.md"]),
    "langage": ("le langage d'expression", []),  # un chapitre à part (D1549)
    "api": ("les API et les échanges", []),  # ma lecture : ajoutée à la liste de D1516 — aucun artefact ne la porte
    "cas": ("les cas d'usage", []),
    "methode": ("la méthode et le projet", []),
}
# Les sections du registre que les décisions citent (« Voir §8.6 ») — le second signal, après l'artefact cité.
SECTIONS = {
    "3": "modele", "3.3": "langage", "4": "reprise", "5.1": "reprise", "5.2": "reprise", "5.3": "reprise", "5.4": "api",
    "5.5": "api", "5.6": "securite", "5.7": "securite", "5.8": "api", "6": "telemetrie", "6.6": "securite",
    "7": "administration", "8.0": "hooks", "8.1": "hooks", "8.2": "hooks", "8.3": "hooks", "8.4": "hooks",
    "8.5": "connecteurs", "8.6": "surfaces", "8.7": "configuration", "8.8": "surfaces",
}
SECTION = re.compile(r"§(\d+(?:\.\d+[a-z]?)?)")
# Les plages des domaines du §1.2 (D643) — le dernier signal avant le défaut.
PLAGES = [(333, 346, "configuration"), (347, 419, "modele"), (420, 436, "hooks"), (437, 569, "surfaces"),
          (570, 601, "hooks")]
ARTEFACT_FAMILLE = {a: f for f, (_, arts) in FAMILLES.items() for a in arts}
# Les mots du titre, quand aucun artefact n'est cité — du plus spécifique au plus général.
MOTS = [
    # le langage, sur les seuls mots qui le nomment ; les agrégats, le select et les fonctions de type se relisent
    # au chapitre 3, où la frontière avec les types se tranche
    ("langage", r"langage d'expression|\blangage\b|\bnull\b|ternaire|coercition|déterminis|conditionnel|\biif\b|"
                r"selon que|catalogue de fonctions|multi-valué|opérateurs?\b|comparateurs?\b"),
    ("api", r"\bAPI\b|pagination|curseur|contrat d'API|endpoint|dépréciation|épinglage|consommateur|rate limit|"
            r"webhook|export|import|CSV|JSON"),
    ("documentation", r"documentation|dictionnaire|plaquette|promotionnel|D\.A\.T\.|guide d'exploitation|persona|"
                      r"complétude|release[-_]notes|glossaire|wizard"),
    ("telemetrie", r"télémétrie|SEQUITUR|seuil|calibration|journalisation|trace"),
    ("securite", r"sécurité|droit|confidentialit|audience|RGPD|authentif|session|chiffre|secret|groupe|allow|"
                 r"anonymis|IDOR|degré|administrator|plancher"),
    ("reprise", r"migration|mapping|reprise|source/|legacy|miroir|coverage|rapprochement|transformation|"
                r"éclatement|fusion|renommage|retour arrière|dry-run"),
    ("connecteurs", r"connecteur|storage|mail|llm|webhook|watcher|SMTP|proxy|S3|sqlite|PostgreSQL|ERP|AD\b"),
    ("hooks", r"\bhook|plugin|extensib|describe|langage|expression|formule|calcul|fonction"),
    ("surfaces", r"surface|composant|écran|formulaire|liste|dashboard|menu|IHM|UI|graphique|planche|impression|"
                 r"PDF|affich|vue|gui\b|cycle|état|wizard"),
    ("administration", r"administration|exploitation|sauvegarde|environnement|version|déploi|instance|sandbox|"
                       r"beta|production|opération|tâche|lot|nettoyage|retention|rétention"),
    ("configuration", r"configuration|YAML|syntaxe|fichier|~\{|clé|settings|arborescence|dossier|forme courte|"
                      r"forme longue|variable|\$\{"),
    ("modele", r"entité|champ|type|relation|identit|historis|agrégat|possession|association|énumér|decimal|"
               r"amount|date|texte|référence|héritage|validation|collection|modèle de données|schéma"),
    ("cas", r"\bcas\b|tiny|enquête|véhicule|banque|entrepôt|Cegid|PDCA"),
]

LIGNE = re.compile(r"^\| D(\d+) \| (.*) \|\s*$")
TITRE = re.compile(r"^\s*\*\*(.+?)\*\*")
REFS_D = re.compile(r"D(\d+)(?:\s*[–-]\s*D?(\d+))?")
REFS_Q = re.compile(r"Q(\d+)")
ARTEFACT = re.compile(r"\b([a-z_]+\.md)\b")
LECTURE = re.compile(r"ma lecture|à confirmer|en proposition", re.I)
# une citation de l'auteur, entre « … », ne porte pas la marque d'une lecture (D1584)
CITATION = re.compile(r"«[^»]*»|(?:confirme|valide|écarte) (?:ma|mes) lectures? de D\d+", re.I)
# Les verbes de la parenthèse, et le lien qu'ils posent de la décision vers sa cible.
VERBES = [
    (r"remplace|retire|annule|abroge|rend caduc|écarte", "remplace"),
    (r"amende|revoit|revient sur|solde|corrige|rectifie|renverse", "amende"),
    # la confirmation lève la marque « à confirmer » de sa cible (D1582)
    (r"confirme|valide|lève", "confirme"),
    (r"précise|étend|complète|exécute|généralise|applique|prolonge|reprend|répare", "précise"),
    (r"clôt|clot|ferme|résout", "clôt"),
    # les appuis ne posent aucun lien, mais bornent la portée du verbe qui précède
    (r"s'appuie|appuie|fonde|borne|suit|après|voir|rappelle|garde|compose|exploite|arbitre|ouvre", "cite"),
]
# un verbe est un mot entier : « annuler » dans un titre n'est pas « annule »
VERBE = re.compile(r"\b(?:" + "|".join(f"(?P<{lien}>{motif})" for motif, lien in VERBES) + r")\b", re.I)
PARENTHESES = re.compile(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)")


def deplier(texte):
    """Les numéros de décision d'un texte, les plages « D1109–D1110 » dépliées."""
    out = set()
    for a, b in REFS_D.findall(texte):
        a = int(a)
        out.update(range(a, int(b) + 1) if b and a <= int(b) <= a + 200 else [a])
    return out


def lire(chemin):
    """Les décisions de la table : numéro, titre, le texte, la justification, les artefacts cités, les liens."""
    with open(chemin, encoding="utf-8") as f:
        lignes = f.read().replace("\r\n", "\n").split("\n")
    decisions = {}
    for n, l in enumerate(lignes, 1):
        m = LIGNE.match(l)
        if not m:
            continue
        num = int(m.group(1))
        reste = m.group(2)
        texte, justification = (reste.rsplit(" | ", 1) + [""])[:2] if " | " in reste else (reste, "")
        t = TITRE.match(texte)
        titre = t.group(1) if t else texte.split(" : «")[0][:160]
        tete = texte[t.end():] if t else texte
        # la parenthèse de tête : avant la citation « … » ; chaque segment porte un verbe et des cibles
        # la tête s'arrête à la citation « : « … » » ; une citation à l'intérieur d'une parenthèse ne la coupe pas
        avant = tete.split(" : «")[0]
        # seules les parenthèses de la tête posent des liens ; le titre et le texte libre n'en posent pas
        dedans = " ; ".join(PARENTHESES.findall(avant))
        liens = []
        for seg in re.split(r"\s*[;—]\s*", dedans):
            # plusieurs verbes dans un segment (« amende D619 …, s'appuie sur D408 ») : chaque verbe prend les
            # cibles qui le suivent, jusqu'au verbe suivant
            verbes = list(VERBE.finditer(seg))
            for i, v in enumerate(verbes):
                lien = v.lastgroup
                fin = verbes[i + 1].start() if i + 1 < len(verbes) else len(seg)
                portee = seg[v.end():fin]
                if lien == "cite":
                    continue
                for cible in deplier(portee):
                    if cible < num:
                        liens.append((lien, cible))
                for q in REFS_Q.findall(portee):
                    liens.append((lien, f"Q{q}"))
        cites = sorted({c for c in deplier(texte + " " + justification) if c < num})
        decisions[num] = {
            "numero": num, "ligne": n, "titre": titre, "texte": texte, "justification": justification,
            "liens": liens, "cite": cites,
            "artefacts": [a for a in ARTEFACT.findall(texte + " " + justification) if a in ARTEFACT_FAMILLE
                          or a.endswith(("_tiny.md", "_enquete.md", "_vehicule.md", "_banque.md", "_entrepot.md"))],
            "lecture": bool(LECTURE.search(CITATION.sub(" ", texte + " " + justification))),
        }
    return decisions


# La relecture de la classification par l'auteur, famille par famille, à l'audit de chaque chapitre (D1526) :
# le numéro → la famille arbitrée, qui l'emporte sur les signaux. Le chapitre 1, la configuration (D1540, le 29/10/2026).
RELECTURE = {
    220: "modele", 222: "modele", 389: "modele",
    223: "api", 225: "api",
    218: "connecteurs",
    221: "hooks",
    224: "documentation", 1222: "documentation",
    502: "surfaces", 529: "surfaces",
    730: "securite", 923: "securite",
    1047: "reprise", 1049: "reprise", 1050: "reprise", 1051: "reprise", 1066: "reprise",
    1383: "methode", 1516: "methode",
}
# Le chapitre 2, le modèle et les types (D1560, le 30/10/2026) : quatre-vingt-sept décisions reclassées.
for _fam, _nums in {
    "reprise": [175, 176, 177, 178, 179, 181, 182, 183, 184, 657, 931, 966, 995, 1006, 1007, 1033, 1037, 1040,
                1053, 1054],
    "documentation": [1119, 1150, 1152, 1160, 1215, 1233, 1253, 1267, 1268, 1269, 1270, 1271, 1274, 1278, 1314],
    "cas": [824, 859, 866, 936, 950, 955, 962, 964, 989, 997, 1000],
    "surfaces": [126, 464, 494, 500, 513, 518, 541, 544, 786, 795],
    "langage": [90, 158, 580, 833, 889, 891, 1551],
    "hooks": [148, 159, 431, 435, 613],
    "securite": [139, 163, 702, 1149, 1326],
    "configuration": [116, 117, 352, 765],
    "connecteurs": [79, 637, 1293],
    "methode": [608, 843, 1546],
    "api": [150, 151],
    "administration": [675],
    "telemetrie": [38],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Le chapitre 3, le langage d'expression (D1584, le 31/10/2026) : douze sorties, quarante-sept entrées.
for _fam, _nums in {
    "modele": [388, 405, 427],
    "surfaces": [560, 567, 783],
    "reprise": [648, 656],
    "hooks": [754],
    "cas": [954, 1003],
    "documentation": [958, 1225, 1226],
    "methode": [1549, 1565],
    "configuration": [321, 802],
    "langage": [35, 36, 254, 571, 575, 576, 578, 579, 584, 587, 593, 659, 760, 817, 818, 841, 842, 872, 934, 971,
                1002, 1015, 1017, 1106, 1109, 1110, 1564] + list(range(1566, 1588)) + [1589],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Le chapitre 4, les surfaces et les composants (D1644, le 01/11/2026) : soixante-sept sorties ; D788, `record`, reste.
for _fam, _nums in {
    "documentation": [1202, 1203, 1204, 1214, 1231, 1232, 1252, 1257, 1266, 1272, 1276, 1287, 1303, 1310, 1343],
    "reprise": [5, 820, 847, 848, 869, 1034, 1042, 1043, 1048, 1057, 1059],
    "cas": [779, 798, 815, 844, 937, 938, 951, 1005, 1019, 1063, 1081],
    "modele": [379, 403, 424, 784, 832, 895, 896, 1120, 1171],
    "methode": [180, 313, 314, 602, 643],
    "administration": [211, 235, 238, 732, 751],
    "configuration": [928, 1117, 1306, 1441, 1523],
    "telemetrie": [736, 739, 1290],
    "securite": [422, 720],
    "connecteurs": [641],
    "surfaces": [788],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Le chapitre 5, les hooks (D1688, le 01/11/2026) : trente-huit sorties — les décisions de la famille qui ne parlent
# pas des hooks ; les opérations au chapitre 6 (D1675).
for _fam, _nums in {
    "modele": [21, 357, 372, 380, 870, 898, 1307],
    "langage": [159],
    "configuration": [221, 416, 1482],
    "surfaces": [431, 443, 466, 471, 499, 516],
    "reprise": [655, 658, 660, 986, 996],
    "cas": [770, 781, 834, 852, 897, 963, 1011, 1012, 1014],
    "documentation": [1112, 1195, 1425],
    "methode": [1588, 1657],
    "operations": [148, 354],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Les tâches et leur supervision (D1689, le 01/11/2026) : les déclencheurs, les droits et la relance au chapitre 6,
# la file, la supervision et l'audit au chapitre 9 — le 10 depuis D1785.
RELECTURE.update({53: "operations", 54: "operations", 87: "operations", 88: "operations", 106: "operations",
                  56: "administration", 61: "administration", 62: "administration"})
# Le chapitre 5, les connecteurs (D1728, le 02/11/2026) : quinze sorties, et l'ouverture du chapitre à la méthode.
for _fam, _nums in {
    "modele": [411, 985],
    "surfaces": [564],
    "administration": [745],
    "reprise": [819, 828],
    "cas": [860, 1004, 1022, 1107, 1552],
    "documentation": [1255],
    "methode": [614, 1435, 1670, 1707],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Le chapitre 6, les opérations (D1740, le 02/11/2026) : quarante-huit entrées, la famille constituée avant l'audit.
RELECTURE.update({_n: "operations" for _n in [
    55, 57, 58, 59, 60, 434, 435, 595, 596, 776, 796, 904, 905, 913, 1679, 1689,   # depuis les hooks
    428, 436, 553, 570, 574, 594, 597, 598, 609, 667, 797, 906,                   # depuis l'administration
    697, 699, 701, 1331, 1333, 1680,                                              # depuis la sécurité
    433, 600, 601, 1606, 1607,                                                    # depuis les surfaces
    430, 432, 24, 881, 1318, 104, 914, 1228, 427]})
# Le wizard (D1754, le 05/11/2026) : six décisions de la documentation aux surfaces, le chapitre 4.
RELECTURE.update({_n: "surfaces" for _n in [546, 547, 548, 549, 551, 552]})
# Le graphe des états (D1755, le 05/11/2026) : le cliquet et le triptyque du when retournent au modèle.
RELECTURE.update({354: "modele", 427: "modele"})
# Les opérations d'administration, dédiées comprises (D1757, le 05/11/2026) : au chapitre 6.
RELECTURE.update({_n: "operations" for _n in [714, 715, 749, 903, 915]})
# Le registre du chapitre 6 (D1761, le 05/11/2026) : les garde-fous des fonctions retournent au langage.
RELECTURE.update({104: "langage"})
# Le chapitre 7, les droits et la sécurité (D1820, le 07/11/2026) : cinquante-neuf sorties, dix-neuf entrées — D699 et
# D1680 reviennent du chapitre 6 (D1740) ; le recentrage du chapitre (D1786) envoie les secrets aux chapitres 9 et 10.
for _fam, _nums in {
    "surfaces": [393, 469, 493, 514, 520, 527, 528, 536, 753, 960],
    "modele": [370, 413, 1108, 1273, 1275, 1279, 1280, 1281, 1289],
    "reprise": [406, 811, 882, 1065, 1067],
    "configuration": [358, 807],
    "moteur": [705, 902],
    "administration": [706, 708, 730, 738, 748, 916],
    "connecteurs": [32, 80],
    "documentation": [1249, 1311, 1338, 1346, 1349, 1352, 1443, 1450, 1490, 1495],
    "operations": [1749, 1756, 1759, 1767, 1776, 1777],
    "methode": [1592, 1732, 1735, 1738, 1783, 1786, 1787],
    "securite": [25, 26, 144, 153, 170, 421, 429, 642, 699, 703, 704, 917, 1320, 1327, 1536, 1680, 1801, 1807, 1816],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Le registre du chapitre 8 (D2018, le 19/11/2026) : le stock de reprise à statuts se tranche avec le module `_migration`,
# dont le détail va à l'administration et l'exploitation (D2010).
RELECTURE.update({_n: "administration" for _n in [181, 182, 183, 184]})
# Le chapitre 8, la reprise et le mapping (D2019, le 19/11/2026) : cent vingt-deux sorties, deux entrées — l'exécution
# d'un passage et le mécanisme de la migration de version vont au moteur (D1880, D1881, D1974), le module `_migration`
# à l'administration (D2010) ; les ouvertures, les clôtures et les consignes du registre à la méthode.
for _fam, _nums in {
    "moteur": [7, 9, 10, 93, 328, 329, 631, 672, 674, 678, 679, 933, 1033, 1034, 1037, 1040, 1041, 1043, 1046, 1047,
               1048, 1049, 1050, 1051, 1052, 1053, 1054, 1055, 1920, 1928, 1952, 1954, 1955, 1974, 1975, 1977, 1978,
               1979, 1994],
    "methode": [1863, 1864, 1865, 1866, 1867, 1868, 1879, 1881, 1887, 1899, 1906, 1912, 1917, 1926, 1931, 1939, 1950,
                1957, 1963, 1967, 1973, 1980, 1991, 1998, 2009, 2017, 2018],
    "administration": [112, 113, 666, 668, 711, 722, 1028, 1030, 1031, 1032, 1057, 1059, 1065, 1066, 1067, 1068, 1070,
                       1072, 1073, 1077, 1078, 1079, 1080],
    "cas": [812, 813, 850, 853, 864, 873, 939, 940, 953, 1008, 1010, 1013, 1020, 1064, 1522, 1962, 2000, 2004, 2006,
            2008],
    "modele": [350, 356, 384, 387, 970, 993, 1965, 1976, 1869, 1870, 1871, 1872, 1873, 1874, 1877, 1878],
    "connecteurs": [634, 849, 1876, 1933, 1934, 1936, 2001, 2002, 2003, 2005],
    "langage": [837, 854, 1919, 1921, 1922, 1924],
    "surfaces": [453, 534, 787, 789, 790],
    "configuration": [968, 1029, 1696, 1960],
    "documentation": [1157, 1241, 1242, 1256],
    "reprise": [2007, 2013],
}.items():
    RELECTURE.update({_n: _fam for _n in _nums})
# Le registre du chapitre 8 (D2020, le 19/11/2026) : trois rangements encore, et les décisions du registre lui-même.
RELECTURE.update({625: "connecteurs", 778: "hooks", 2019: "methode", 2020: "methode", 2021: "methode",
                  2022: "methode", 2023: "methode", 2024: "methode"})
RELECTURE.update({2025: "reprise", 2026: "reprise", 2027: "reprise", 2028: "reprise",
                  2029: "reprise", 2030: "reprise", 2031: "reprise", 2032: "methode", 2033: "methode", 2034: "methode", 2035: "methode", 2036: "reprise", 2037: "reprise", 2038: "reprise", 2039: "reprise", 2040: "reprise",
                  2041: "reprise", 2042: "reprise", 2043: "reprise", 2044: "reprise",
                  2045: "reprise", 2046: "reprise", 2047: "reprise", 2048: "methode", 2049: "reprise", 2050: "reprise", 2051: "reprise", 2052: "reprise", 2053: "reprise", 2054: "reprise", 2055: "reprise", 2056: "methode", 2057: "reprise", 2058: "reprise", 2059: "reprise", 2060: "reprise", 2061: "reprise", 2062: "reprise", 2063: "reprise", 2064: "reprise", 2065: "methode", 2066: "reprise", 2067: "reprise", 2068: "methode", 2069: "methode", 2070: "methode", 2071: "methode", 2072: "methode", 2073: "methode", 2074: "methode", 2075: "methode", 2076: "operations", 2077: "methode", 2078: "reprise", 2079: "operations", 2080: "methode", 2081: "reprise", 2082: "surfaces", 2083: "surfaces", 2084: "surfaces", 2085: "configuration", 2086: "configuration", 2087: "reprise", 2088: "reprise", 2089: "reprise", 2090: "reprise", 2091: "reprise", 2092: "reprise", 2093: "reprise", 2094: "reprise", 2095: "reprise", 2096: "reprise", 2097: "reprise", 2098: "reprise", 2099: "reprise", 2100: "reprise", 2101: "reprise", 2102: "reprise", 2103: "reprise", 2104: "operations", 2105: "reprise", 2106: "reprise", 2107: "reprise", 2108: "reprise", 2109: "reprise", 2110: "reprise", 2111: "reprise", 2112: "reprise", 2113: "reprise", 2114: "reprise", 2115: "reprise", 2116: "reprise", 2117: "reprise", 2118: "reprise", 2119: "reprise", 2120: "reprise", 2121: "reprise", 2122: "reprise", 2123: "reprise", 2124: "reprise", 2125: "reprise", 2126: "reprise", 2127: "methode", 2128: "methode", 2131: "methode", 2132: "methode", 2133: "methode"})

# Le chapitre 9, le fonctionnement du moteur (D2129, le 23/11/2026) : quarante-trois entrées, la famille constituée à
# l'ouverture — le démarrage d'une version (D1784, D1785), le secours, les secrets et le chiffrement, que le recentrage du
# chapitre 7 envoie au moteur (D1786), l'exécution d'un passage et ce qu'il laisse (D1880, D1881, D1928) ; l'ouverture
# et l'écriture du chapitre à la méthode.
RELECTURE.update({_n: "moteur" for _n in [
    326, 327, 330, 331, 332, 344, 801, 920, 921, 922, 927, 928,              # le démarrage d'une version
    8, 675, 676, 677,                                                        # la migration de version, à chaud
    33, 81, 718, 745,                                                        # le secours
    706, 707, 708, 730, 901, 915, 916, 918, 919, 944,                        # les secrets et le chiffrement
    861, 862, 1032, 1036, 1056, 1057, 1059, 1060, 1065, 1068, 1077, 1079, 1080]})  # le passage et ce qu'il laisse
RELECTURE.update({1784: "methode", 1785: "methode", 2129: "methode", 2130: "methode", 2150: "methode"})
# La relecture du chapitre 9 par l'auteur (D2134, le 28/11/2026) : ses remarques sont de la famille du chapitre.
RELECTURE.update({2134: "moteur", 2135: "moteur", 2136: "moteur", 2137: "moteur", 2138: "moteur", 2139: "moteur", 2140: "moteur", 2141: "moteur", 2142: "moteur", 2143: "moteur", 2144: "moteur", 2145: "moteur", 2146: "moteur", 2147: "moteur", 2148: "moteur", 2149: "moteur", 2151: "moteur", 2152: "moteur", 2153: "moteur", 2154: "moteur", 2155: "moteur", 2156: "moteur", 2157: "moteur", 2158: "moteur", 2159: "moteur", 2160: "moteur", 2161: "moteur", 2162: "moteur", 2163: "moteur", 2164: "moteur", 2165: "moteur", 2166: "moteur", 2167: "moteur", 2168: "moteur", 2169: "moteur", 2170: "moteur", 2171: "moteur", 2172: "moteur", 2173: "moteur", 2174: "moteur", 2175: "moteur", 2176: "moteur", 2177: "moteur", 2178: "moteur", 2179: "moteur", 2180: "moteur", 2181: "moteur", 2182: "moteur", 2183: "moteur", 2184: "moteur", 2185: "moteur", 2186: "moteur", 2187: "moteur", 2188: "moteur", 2190: "moteur", 2191: "moteur", 2192: "moteur", 2193: "moteur", 2194: "moteur", 2196: "moteur"})

# Le chapitre 10, l'administration et l'exploitation (D2202, le 29/11/2026) : la famille constituée à l'ouverture, dans le
# mode à l'essai (D2128) — vingt-six entrées, ce que les chapitres 6, 7, 8 et 9 lui envoient (D1689, D1810, D1811, D2010,
# D2018, D2098) et ce qui parle de l'administrateur dans l'application ; quarante-neuf sorties, les décisions que
# administration.md citait sans qu'elles soient de son sujet, chacune vers la famille de son chapitre.
RELECTURE.update({_n: "administration" for _n in [
    57, 60,                                                   # la supervision des tâches : la relance, l'invalidation
    712, 713, 717, 719, 720, 721, 723, 747, 1789,             # les comptes et leur quotidien, l'entité user, _administration
    731, 732, 1452,                                           # la santé, l'accueil de l'administrateur
    1444,                                                     # la veille des CVE
    725, 726, 728, 729,                                       # le lien actif/passif, la restauration, les bibliothèques
    800, 926,                                                 # la journalisation cadrée, le throttling
    1810, 1811,                                               # la rétention des journaux, la profondeur d'history
    2010, 2018,                                               # le module _migration au chapitre 10, D181–D184 au module
    2098]})                                                   # le cadre des commandes de syncytium
RELECTURE.update({_n: "methode" for _n in [2, 18, 19, 1693, 1824, 2202]})
RELECTURE.update({_n: "moteur" for _n in [67, 1066, 1067, 1072]})
RELECTURE.update({_n: "operations" for _n in [211, 235, 238, 1757, 1861]})
RELECTURE.update({_n: "configuration" for _n in [322, 324, 325, 336, 338, 340, 342, 345, 415, 618, 803, 804, 805]})
RELECTURE.update({_n: "modele" for _n in [378, 769, 772]})
RELECTURE.update({_n: "reprise" for _n in [407, 670]})
RELECTURE.update({_n: "cas" for _n in [884, 947, 952, 977, 978, 979, 982, 1018]})
RELECTURE.update({462: "surfaces", 698: "securite"})
RELECTURE.update({_n: "connecteurs" for _n in [622, 681, 684, 688]})
RELECTURE.update({_n: "documentation" for _n in [1156, 1191, 1192]})
# L'écriture du chapitre 10 : D2208, l'instance, proposée par l'auteur pendant l'écriture, est de la famille.
RELECTURE.update({2208: "administration"})



def classer(d):
    """La famille d'une décision : la relecture de l'auteur, sinon l'artefact le plus cité, sinon la section,
    les mots du titre puis du texte, la plage du domaine, sinon la méthode."""
    if d["numero"] in RELECTURE:
        return RELECTURE[d["numero"]], "relecture"
    comptes = Counter()
    for a in d["artefacts"]:
        comptes[ARTEFACT_FAMILLE.get(a, "cas")] += 1
    if comptes:
        return comptes.most_common(1)[0][0], "artefact"
    # le renvoi « Voir §n » : la sous-section d'abord, puis la section (§3.2c, le narratif, ne dit rien)
    for sec in SECTION.findall(d["texte"] + " " + d["justification"]):
        if sec == "3.2c":
            continue
        fam = SECTIONS.get(sec) or SECTIONS.get(sec.split(".")[0])
        if fam:
            return fam, "section"
    for champ, source in ((d["titre"], "mots du titre"), (d["texte"], "mots du texte")):
        for fam, motif in MOTS:
            if re.search(motif, champ, re.I):
                return fam, source
    for a, b, fam in PLAGES:
        if a <= d["numero"] <= b:
            return fam, "plage du domaine"
    return "methode", "défaut"


def calculer(decisions):
    """Le statut et les liens inverses de chaque décision."""
    inverses = defaultdict(lambda: defaultdict(list))  # cible → lien → [auteurs]
    for d in decisions.values():
        for lien, cible in d["liens"]:
            inverses[cible][lien].append(d["numero"])
    for d in decisions.values():
        inv = inverses.get(d["numero"], {})
        d["remplacee_par"] = sorted(inv.get("remplace", []))
        d["amendee_par"] = sorted(inv.get("amende", []))
        d["precisee_par"] = sorted(inv.get("précise", []))
        d["close_par"] = sorted(inv.get("clôt", []))
        d["confirmee_par"] = sorted(inv.get("confirme", []))
        d["lecture_ouverte"] = d["lecture"] and not d["confirmee_par"]
        d["statut"] = ("remplacée" if d["remplacee_par"] else "amendée" if d["amendee_par"] else "acceptée")
        d["famille"], d["famille_source"] = classer(d)
    return decisions


def resume(decisions):
    fams = Counter(d["famille"] for d in decisions.values())
    sources = Counter(d["famille_source"] for d in decisions.values())
    statuts = Counter(d["statut"] for d in decisions.values())
    print(f"# Les décisions du registre — {len(decisions)} lignes, D1 à D{max(decisions)}\n")
    print("## Les familles (D1516)\n\n| La famille | Le titre | Les décisions | Les artefacts |\n|---|---|---|---|")
    for fam, (titre, arts) in FAMILLES.items():
        print(f"| `{fam}` | {titre} | {fams.get(fam, 0)} | {', '.join(arts) or '—'} |")
    print(f"\nLa classification : {sources['relecture']} par la relecture de l'auteur (D1526), "
          f"{sources['artefact']} par l'artefact cité, {sources['section']} par la section "
          f"citée, {sources['mots du titre']} par les mots du titre, {sources['mots du texte']} par les mots du "
          f"texte, {sources['plage du domaine']} par la plage du domaine (§1.2), {sources['défaut']} par défaut "
          f"(la méthode) — à relire (D1516).\n")
    print("## Les statuts (D1392)\n")
    for s in ("acceptée", "amendée", "remplacée"):
        print(f"- {s} : {statuts.get(s, 0)}")
    lectures = sum(1 for d in decisions.values() if d["lecture_ouverte"])
    levees = sum(1 for d in decisions.values() if d["lecture"] and d["confirmee_par"])
    liens = sum(len(d["liens"]) for d in decisions.values())
    print(f"- une lecture à confirmer sur la ligne : {lectures} (et {levees} levées par une confirmation)"
          f"\n\nLes liens posés : {liens} "
          f"(amende {sum(1 for d in decisions.values() for l, _ in d['liens'] if l == 'amende')}, "
          f"précise {sum(1 for d in decisions.values() for l, _ in d['liens'] if l == 'précise')}, "
          f"confirme {sum(1 for d in decisions.values() for l, _ in d['liens'] if l == 'confirme')}, "
          f"remplace {sum(1 for d in decisions.values() for l, _ in d['liens'] if l == 'remplace')}, "
          f"clôt {sum(1 for d in decisions.values() for l, _ in d['liens'] if l == 'clôt')}).")


def familles(decisions):
    par = defaultdict(list)
    for d in decisions.values():
        par[d["famille"]].append(d)
    for fam, (titre, _) in FAMILLES.items():
        print(f"\n## `{fam}` — {titre} ({len(par[fam])})\n")
        for d in par[fam]:
            marque = "" if d["famille_source"] == "artefact" else f" *({d['famille_source']})*"
            print(f"- D{d['numero']} — {d['titre'][:110]}{marque}")


def audit(decisions, fam, racine):
    titre, arts = FAMILLES[fam]
    textes = {}
    for a in arts:
        p = os.path.join(racine, "docs", a)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                textes[a] = f.read()
    cites = set()
    for t in textes.values():
        cites |= deplier(t)
    mienne = [d for d in decisions.values() if d["famille"] == fam]
    print(f"# L'audit de la famille `{fam}` — {titre} — avant le déplacement (D1521)\n")
    print(f"Les artefacts : {', '.join(textes) or 'aucun'} ; {len(mienne)} décisions de la famille.\n")
    print("## 1. Les décisions amendées ou remplacées — à confronter au texte\n")
    for d in mienne:
        if d["statut"] != "acceptée":
            par = d["remplacee_par"] or d["amendee_par"]
            ou = "citée" if d["numero"] in cites else "NON citée"
            print(f"- D{d['numero']} ({d['statut']} par {', '.join(f'D{x}' for x in par)} ; {ou}) — {d['titre'][:100]}")
    print("\n## 2. Les décisions de la famille que les artefacts ne citent pas — à vérifier\n")
    for d in mienne:
        if d["numero"] not in cites:
            print(f"- D{d['numero']} ({d['statut']}) — {d['titre'][:100]}")
    print("\n## 3. Les décisions qui portent une lecture à confirmer\n")
    for d in mienne:
        if d["lecture_ouverte"]:
            print(f"- D{d['numero']} — {d['titre'][:100]}")
    print("\n## 4. Les marques « en proposition » des artefacts\n")
    for a, t in textes.items():
        for n, l in enumerate(t.split("\n"), 1):
            if "en proposition" in l:
                print(f"- `{a}:{n}` — {l.strip()[:110]}")


def montrer(d):
    print(f"# D{d['numero']} — {d['titre']}\n")
    print(f"- la famille : `{d['famille']}` ({d['famille_source']}) ; le statut : {d['statut']}"
          f"{' ; une lecture à confirmer' if d['lecture_ouverte'] else ''}"
          f"{' ; sa lecture confirmée' if d['lecture'] and d['confirmee_par'] else ''}")
    for k, lib in (("amendee_par", "amendée par"), ("remplacee_par", "remplacée par"),
                   ("precisee_par", "précisée par"), ("confirmee_par", "confirmée par"),
                   ("close_par", "close par")):
        if d[k]:
            print(f"- {lib} : {', '.join(f'D{x}' for x in d[k])}")
    if d["liens"]:
        print("- pose : " + ", ".join(f"{l} {c if isinstance(c, str) else f'D{c}'}" for l, c in d["liens"]))
    print(f"- la ligne {d['ligne']} du registre ; cite {len(d['cite'])} décisions")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    chemin = sys.argv[1]
    racine = os.path.dirname(os.path.dirname(os.path.abspath(chemin)))
    decisions = calculer(lire(chemin))
    args = sys.argv[2:]
    if not args:
        resume(decisions)
    elif args[0] == "--familles":
        familles(decisions)
    elif args[0] == "--audit" and len(args) > 1:
        if args[1] not in FAMILLES:
            sys.exit(f"famille inconnue : {args[1]} — {', '.join(FAMILLES)}")
        audit(decisions, args[1], racine)
    elif args[0] == "--decision" and len(args) > 1:
        num = int(args[1].lstrip("D"))
        montrer(decisions[num])
    elif args[0] == "--numeros" and len(args) > 1:
        # les numéros d'une famille, en plages compactes — la liste des décisions d'un chapitre, pour son README
        if args[1] not in FAMILLES:
            sys.exit(f"famille inconnue : {args[1]} — {', '.join(FAMILLES)}")
        nums = sorted(d["numero"] for d in decisions.values() if d["famille"] == args[1])
        plages, debut, prev = [], None, None
        for n in nums + [None]:
            if debut is None:
                debut = prev = n
            elif n is not None and n == prev + 1:
                prev = n
            else:
                plages.append(f"D{debut}" if debut == prev else f"D{debut}–D{prev}")
                debut = prev = n
        print(f"{len(nums)} décisions : " + ", ".join(plages))
    elif args[0] == "--json" and len(args) > 1:
        with open(args[1], "w", encoding="utf-8") as f:
            json.dump(list(decisions.values()), f, ensure_ascii=False, indent=1)
        print(f"{len(decisions)} décisions écrites dans {args[1]}")
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
