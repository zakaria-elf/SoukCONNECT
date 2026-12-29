# Rapport de mesures · TP5

Binôme : Zakaria El Fadili / Prof M. Lakhdissi · Date : 29 décembre 2026 · Python 3.12

## 1. Prédictions (écrites avant les mesures)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre aléatoire | O(h + k), avec h ≈ log n | environ 10 unités ou moins |
| Liste triée + bisect | O(log n + k) | environ 1 à 2 unités |
| Construction de l'arbre avec des prix triés | O(n) insertions de coût h, donc O(n²) | doubler n multiplie le temps par environ 4 |

## 2. Mesures

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 22 | 2.394146 | 0.179548 | 0.018185 |
| 10 000 | 31 | 35.047898 | 1.606174 | 0.049855 |
| 100 000 | 39 | 304.722271 | 37.327676 | 1.361043 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

1. La mesure concorde globalement avec les prédictions : de 1 000 à 100 000, le filtre linéaire passe d'environ 2,39 ms à 304,72 ms, soit un rapport proche de 127 pour une augmentation de taille par 100. L'arbre passe de 0,18 ms à 37,33 ms, autour de 207 fois, tandis que le comportement reste dominé par sa hauteur logarithmique et le nombre de résultats.
2. Les écarts proviennent des coûts constants : les comparaisons de `Decimal`, la construction des listes de produits dans chaque fourchette, le cache du processeur et le ramasse-miettes. `bisect` reste plus rapide grâce à ses opérations natives sur une liste triée.
3. Pour l'écran « produits entre 100 et 300 DH », une liste triée avec `bisect` est efficace pour des données principalement lues. Un ABR devient intéressant si les insertions sont fréquentes, à condition qu'il reste équilibré ; sinon sa hauteur dégénérée dégrade les opérations vers O(n).
