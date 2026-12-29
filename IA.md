# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.

Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-12-16 | TP1 | ChatGPT | Expliquer les commandes Git, Python et la structure du projet | Explications et instructions adaptées à Linux Mint | Commandes adaptées à Linux et vérifiées par exécution | Exécution des commandes et tests |
| 2026-12-29 | TP2 | GitHub Copilot | Audit des défauts fréquents d'une modélisation produits/paiements générée par IA | Cadre retenu : exceptions métier, `Decimal`, encapsulation, table de transitions | Rejeté : héritage profond, gestionnaires fourre-tout, getters/setters inutiles, `float` et règles métier dispersées | Tests pytest, exécution du scénario et ruff |
| 2026-12-29 | TP3 | GitHub Copilot | Implémentation des hiérarchies de produits, paiements polymorphes et stratégies de remise | Produit abstrait, sous-classes, ABC et Protocol retenus | Rejeté : cascade de `isinstance`, héritage profond inutile et modification de `Commande` pour chaque nouveau paiement | Tests pytest, exécution du scénario et ruff |
| 2026-12-29 | TP4 | GitHub Copilot | Implémentation des piles, files chaînées, annulation/rétablissement, catalogue indexé et mesures | Structures adaptées aux opérations dominantes et benchmark médian retenus | Rejeté : `list.pop(0)` pour une file et parcours linéaire pour les SKU | 69 tests pytest, mesures et ruff |
| 2026-12-29 | TP5 | GitHub Copilot | Implémentation du Composite, parcours récursifs, ABR de prix et benchmark graphique | Composite récursif, ABR itératif, médiane et rapport retenus | Rejeté : parcours récursif illimité sur ABR dégénéré et mesure sans répétition | 106 tests pytest, ruff et benchmark reproductible |
| 2026-12-29 | TP6 | GitHub Copilot | Finalisation de la couverture, des fixtures, des doublures, du kata des codes promo et de la configuration CI/SonarQube | Fixtures, doublures AAA/FIRST, dataclass figée, adaptateur Strategy, configuration de qualité retenus | Rejeté : implémentation avant les tests, mocks excessifs, clés ou jetons Sonar commités | 126 tests pytest, couverture 91,25 %, ruff et rapports HTML/XML |

