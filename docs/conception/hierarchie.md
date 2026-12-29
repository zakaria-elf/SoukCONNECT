# Hiérarchie et interfaces du TP3

## Produits

`Produit` est une classe abstraite commune aux produits en stock, sur mesure et numériques.
Les sous-classes redéfinissent leur disponibilité, leur poids et leur délai.

## Paiements

`MoyenPaiement` est une classe abstraite. `Commande` utilise uniquement son contrat `payer()`.
Ajouter un moyen revient à créer une nouvelle implémentation sans modifier `Commande`.

## Remises

`PolitiqueRemise` est un `Protocol` implicite. Toute classe fournissant `appliquer()` peut être utilisée.
Cela illustre une stratégie interchangeable sans héritage explicite.
