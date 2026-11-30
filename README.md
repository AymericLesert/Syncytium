# Syncytium

**Syncytium est un framework, pas une application.** Il lit une description
de données et fait vivre, sans une ligne de code, la base, les écrans, les
API et la documentation d'une application métier.

## Le projet, en quelques mots

Voici comment je l'ai présenté sur LinkedIn, en août 2026, au début de sa
refonte avec Claude :

> Depuis le 12 juin, Claude Fable 5 m'accompagne dans la refonte d'un projet
> que je porte depuis 2016 : Syncytium. Les concepts sont toujours vivaces
> dans mon esprit mais la technologie que j'utilise est vieillissante…
>
> En biologie, un syncytium est une cellule unique à plusieurs noyaux, née de
> la fusion de cellules qui partagent désormais un même corps. Le projet
> tente de regrouper dans un même dessein les différentes composantes d'une
> application informatique. Le cœur d'une application repose sur la donnée
> et sa structure. Alors, pourquoi ne pas aller plus loin et générer des
> applications rien qu'en déclarant un méta-modèle ?
>
> — [le 11 août](https://www.linkedin.com/posts/aymeric-lesert-19491277_depuis-le-12-juin-claude-fable-5-maccompagne-activity-7492853400976560128-3Z3X)
> et [le 17 août 2026](https://www.linkedin.com/posts/aymeric-lesert-19491277_la-semaine-derni%C3%A8re-jai-d%C3%A9but%C3%A9-une-s%C3%A9rie-activity-7495242314890608640-jQA7)

Le nom encode l'architecture : une membrane unique, plusieurs noyaux
autonomes.

![Planche I — La cellule : la membrane, les récepteurs, les noyaux, les ribosomes, les mitochondries, les vésicules](docs/images/planche-I-la-cellule.svg)

*La planche I, « La cellule », publiée le 3 septembre 2026 : la membrane
est les connecteurs, les récepteurs l'authentification et les droits, les
noyaux les modules déclarés en YAML, les ribosomes les surfaces générées,
les mitochondries les champs calculés, les vésicules les opérations et
les hooks ; le cytoplasme est le socle.*

1. **La membrane, le framework.** Syncytium, le tissu commun : le moteur
   open source. C'est ce dépôt.
2. **Un noyau, une solution.** Une application métier décrite sur le
   framework. Le concepteur écrit la description, en YAML.
3. **La cellule, la solution en service.** La solution déployée chez une
   TPE, avec ses données, ses comptes et sa propre vie : ses
   installations, une par environnement, et les instances d'exécution
   qui les font tourner.

Deux rythmes en découlent. Le moteur évolue sur sollicitation, par une
mise à jour technique. La description évolue à chaud : une nouvelle version
se dépose, les données migrent, les écrans et les API suivent.

## La finalité

Syncytium vise à formaliser un système d'information dans une description
structurée, indépendante de son implémentation, afin de permettre aux
humains et à l'intelligence artificielle de le concevoir, le construire,
l'exploiter, le documenter et le faire évoluer.

Quatre ambitions s'y complètent :

1. **Structurer** : décrire les données, les processus, les règles et les
   responsabilités. Le concepteur écrit les entités et leurs champs, les
   opérations, les contrôles, les groupes et leurs droits.
2. **Comprendre** : rendre explicites les connaissances métier,
   documentaires et réglementaires. La description porte ses propres
   explications, et la documentation s'en génère.
3. **Construire** : permettre différentes implémentations à partir d'un
   socle commun. L'implémentation est la concrétisation du projet : son
   architecture technique et son développement. Les spécifications se
   partagent avec la communauté : une autre équipe peut se les
   approprier et développer sa propre solution. L'auteur développera la
   sienne, pour les besoins de ses clients.
4. **Faire évoluer** : exploiter l'IA pour accompagner la transformation
   continue du système d'information. Une nouvelle version se dépose, les
   données migrent ; le moteur donne à l'IA ses consignes pour construire
   ou améliorer une application.

La spécification n'est donc pas un simple préalable au développement.
Elle est déjà une première réalisation du projet : elle formalise la
connaissance et les principes sur lesquels l'IA et les implémentations
travailleront. Syncytium ne part plus du logiciel pour construire le
système d'information. Il part de la description du système
d'information pour produire les logiciels qui lui sont nécessaires.

## Une application en vingt-neuf lignes

Tout Syncytium tient dans cette promesse. Voici une application complète,
un annuaire, telle que le concepteur l'écrit :

```yaml
from: Syncytium-1.0
name: tiny
description: Une entité, quatre champs et une application complète avec API et documentation

environments:
  home:
    description: Exécution en mode local
    storage: sqlite

versions:
  production:
    environment: home

    1.0.0.0:
      release_notes: Version 1 de l'annuaire

      migrations:
        legacy: csv[personne]

      annuaire:
        personne:
          description: Les membres de l'entreprise
          label: "{prenom} {nom}"
          identity: [nom, prenom]
          fields:
            nom: text[..40]
            prenom: text[..40]
            age: integer
            fonction: text[..60]
```

De ces vingt-neuf lignes naissent la base et sa migration, la reprise d'un
fichier existant, l'écran de liste et le formulaire, l'API versionnée,
l'export et l'import, et la documentation de l'application dans toutes
ses formes. Le fichier est dans
[examples/01_tiny/](examples/01_tiny/).

## La documentation

La documentation du projet est dans [docs/](docs/README.md). Elle est **en
cours de réécriture**, chapitre par chapitre : chaque chapitre est relu
contre les décisions qui le fondent, découpé en documents courts, puis
réécrit pour être didactique, illustré d'exemples et lisible dans GitHub.
Le plan et l'avancement, chapitre par chapitre, sont dans
[docs/README.md](docs/README.md) ; le plan complet de la conception — les
domaines, les rangs, les étapes, les chapitres, chacun avec son état et sa
date de fin — est dans [docs/histoire/plan.md](docs/histoire/plan.md).

Les mots du projet, de l'agrégat au type, sont définis dans
[le glossaire](docs/glossaire.md).

Les chapitres, dans l'ordre du plan :

1. [La configuration](docs/syncytium/01-configuration/README.md) — réécrit.
2. [Le modèle](docs/syncytium/02-modele/README.md) — réécrit.
3. [Le langage d'expression](docs/syncytium/03-langage/README.md) — réécrit.
4. [Les surfaces et les composants](docs/syncytium/04-composants/README.md) — réécrit.
5. [Les connecteurs](docs/syncytium/05-connecteurs/README.md) — réécrit.
6. [Les opérations](docs/syncytium/06-operations/README.md) — réécrit.
7. [Les droits et la sécurité](docs/syncytium/07-securite/README.md) — réécrit.
8. [La migration](docs/syncytium/08-migration/README.md) — fait.
9. [Le fonctionnement du moteur](docs/syncytium/09-moteur/README.md) — fait.
10. [L'administration et l'exploitation](docs/syncytium/10-administration/README.md) — écrit, en relecture.
11. La télémétrie.
12. La documentation générée.
13. Les API et les échanges.
14. Les cas d'usage.
15. La méthode et le projet.

Les hooks n'ont pas de chapitre : chaque famille se décrit à la fin du
chapitre de ses composants, le mécanisme au chapitre 1 (D1673).

À côté des chapitres : [le registre de conception](docs/conception.md),
les décisions numérotées, les questions et le journal des échanges depuis
juin 2026, trop gros pour l'affichage de GitHub et découpé en dernier ;
[les cas d'usage](usecases/) et [leurs configurations](examples/), cinq
cas, du tiny à l'entrepôt de données.

## L'état du projet

🚧 **Phase de conception.** Aucun code n'est écrit : tout est débattu point
par point, consigné au registre, puis documenté. Le code viendra quand la
documentation sera complète.

## Licence

Ce projet est distribué sous licence **GNU Affero General Public License
v3.0** (voir [LICENSE](LICENSE)). Toute version modifiée du moteur, y
compris proposée en tant que service en ligne, doit être publiée sous la
même licence : Syncytium est un bien commun et le restera.
