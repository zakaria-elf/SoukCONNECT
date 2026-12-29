# Rapport de mesures · TP5

Binôme : Zakaria El Fadili / Prof M. Lakhdissi · Date : 29 décembre 2026 · Machine : Dell Latitude 5300 · Python 3.12.3

## 1. Prédictions (écrites avant les mesures)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre aléatoire | O(h + k), avec h ≈ log n | environ 10 unités ou moins |
| Liste triée + bisect | O(log n + k) | environ 1 à 2 unités |
| Construction de l'arbre avec des prix triés | O(n²) | doubler n multiplie le temps par environ 4 |

## 2. Mesures

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 22 | 2.004653 | 0.115521 | 0.016949 |
| 10 000 | 31 | 30.115254 | 1.131001 | 0.048280 |
| 100 000 | 39 | 316.209408 | 35.432484 | 0.660546 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. La prédiction linéaire est vérifiée : de 1 000 à 100 000 produits, le filtre passe d'environ 2,005 ms à 316,209 ms, soit un rapport voisin de 158 pour une augmentation de taille par 100 ; cela correspond bien à O(n). L'arbre aléatoire passe de 0,116 ms à 35,432 ms et `bisect` de 0,017 ms à 0,661 ms, avec des coûts aussi influencés par le nombre de résultats.
2. Les écarts proviennent des constantes d'exécution : comparaisons de `Decimal`, construction des listes, accès mémoire, cache du processeur et ramasse-miettes. Les opérations natives de `bisect` restent nettement plus rapides sur une liste déjà triée.
3. Pour l'écran « produits entre 100 et 300 DH », une liste triée avec `bisect` est optimale si les données sont principalement lues et triées une fois. Un ABR devient intéressant avec des insertions fréquentes, à condition qu'il reste équilibré ; insérer des prix déjà triés produit une longue branche de hauteur 100 000, ce qui dégrade les opérations vers O(n).
