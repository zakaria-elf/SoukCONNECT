# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Dépiler / empiler | O(1) |
| Préparer les commandes dans l'ordre d'arrivée | File chaînée / `deque` | Enfiler / défiler | O(1) |
| Retrouver un produit par sa référence (SKU) | Table de hachage (`dict`) | Recherche | O(1) en moyenne |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | Tableau dynamique (`list`) | Décalage des éléments | O(n) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra 100 unités pour 100 000.

## Résultats mesurés

| n | linéaire (ms) | index (ms) | pop(0) (ms) | popleft (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.08440 | 0.00015 | 0.13088 | 0.05138 |
| 10 000 | 0.77444 | 0.00015 | 9.10509 | 0.43912 |
| 100 000 | 9.16553 | 0.00014 | 1187.59580 | 4.60925 |

Quand `n` est multiplié par 10, la recherche linéaire augmente environ dix fois.
L'accès par index reste pratiquement constant. `pop(0)` devient quadratique sur tout le vidage
et explose à 100 000 éléments, alors que `popleft()` reste proportionnel à `n` à chaque opération O(1).
