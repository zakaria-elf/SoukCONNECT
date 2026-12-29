# Modèle objet de SoukConnect (TP2)

```mermaid
classDiagram
    class Cooperative {
        -nom: str
        -ville: str
        +publier(produit)
        +valeur_stock() Decimal
    }
    class Produit {
        -sku: str
        -nom: str
        -prix: Decimal
        -stock: int
        +reserver(quantite)
        +liberer(quantite)
        +est_disponible(quantite) bool
    }
    class Client {
        -nom: str
        -email: str
        +est_pro() bool
    }
    class Panier {
        +ajouter(produit, quantite)
        +retirer(produit, quantite)
        +sous_total() Decimal
    }
    class LignePanier {
        +quantite: int
        +sous_total() Decimal
    }
    class Commande {
        -numero: str
        -statut: StatutCommande
        +depuis_panier(panier)$ Commande
        +payer()
        +expedier()
        +annuler()
        +total() Decimal
    }
    class LigneCommande {
        +prix_unitaire: Decimal
        +quantite: int
    }

    Cooperative "1" o-- "*" Produit : publie
    Panier "1" *-- "*" LignePanier
    LignePanier --> Produit
    Panier --> Client
    Commande "1" *-- "1..*" LigneCommande
    LigneCommande --> Produit
    Commande --> Client
```

## Choix de conception

- Le stock ne se modifie que par `reserver()`, `liberer()` et `reapprovisionner()`.
- Les prix sont des `Decimal`, jamais des `float`.
- Le panier vérifie la disponibilité ; la commande réserve le stock sans état partiel.
- Une ligne de commande fige son prix.
- Les transitions de commande sont décrites par `TRANSITIONS`.
