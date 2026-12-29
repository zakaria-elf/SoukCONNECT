"""L'arbre des catégories du catalogue (pattern Composite)."""

from __future__ import annotations

from collections import deque
from decimal import Decimal

from soukconnect.produit import Produit

SEPARATEUR = " › "


class Categorie:
    """Un nœud de l'arbre : sous-catégories et produits."""

    def __init__(self, nom: str):
        if not isinstance(nom, str) or not nom.strip():
            raise ValueError("Le nom de la catégorie est obligatoire")
        self.nom = nom.strip()
        self._parent: Categorie | None = None
        self._enfants: list[Categorie] = []
        self._produits: list[Produit] = []

    def ajouter_sous_categorie(self, nom: str) -> Categorie:
        if any(enfant.nom == nom for enfant in self._enfants):
            raise ValueError(f"« {nom} » existe déjà sous « {self.nom} »")
        enfant = Categorie(nom)
        enfant._parent = self
        self._enfants.append(enfant)
        return enfant

    def ajouter_produit(self, produit: Produit) -> None:
        self._produits.append(produit)

    @property
    def parent(self) -> Categorie | None:
        return self._parent

    @property
    def enfants(self) -> tuple[Categorie, ...]:
        return tuple(self._enfants)

    @property
    def produits(self) -> tuple[Produit, ...]:
        return tuple(self._produits)

    def nombre_produits(self) -> int:
        """Nombre de produits du nœud et de toutes ses sous-catégories."""
        return len(self._produits) + sum(enfant.nombre_produits() for enfant in self._enfants)

    def valeur_stock(self) -> Decimal:
        """Valeur du stock du nœud et de toutes ses sous-catégories."""
        propre = sum((produit.valeur_stock() for produit in self._produits), Decimal("0"))
        descendants = sum((enfant.valeur_stock() for enfant in self._enfants), Decimal("0"))
        return propre + descendants

    def quantite_stock(self) -> int:
        """Quantité totale en stock du nœud et de ses sous-catégories."""
        propre = sum(getattr(produit, "stock", 0) for produit in self._produits)
        descendants = sum(enfant.quantite_stock() for enfant in self._enfants)
        return propre + descendants

    def tous_les_produits(self) -> list[Produit]:
        """Parcours en profondeur préfixe."""
        resultat = list(self._produits)
        for enfant in self._enfants:
            resultat.extend(enfant.tous_les_produits())
        return resultat

    def trouver(self, nom: str) -> Categorie | None:
        if self.nom == nom:
            return self
        for enfant in self._enfants:
            resultat = enfant.trouver(nom)
            if resultat is not None:
                return resultat
        return None

    def hauteur(self) -> int:
        """Une feuille est à la hauteur 0."""
        if not self._enfants:
            return 0
        return 1 + max(enfant.hauteur() for enfant in self._enfants)

    def parcours_largeur(self) -> list[str]:
        resultat: list[str] = []
        file: deque[Categorie] = deque([self])
        while file:
            categorie = file.popleft()
            resultat.append(categorie.nom)
            file.extend(categorie._enfants)
        return resultat

    def afficher(self, niveau: int = 0) -> str:
        lignes = ["  " * niveau + f"{self.nom} ({self.nombre_produits()})"]
        for enfant in self._enfants:
            lignes.append(enfant.afficher(niveau + 1))
        return "\n".join(lignes)

    def profondeur(self) -> int:
        niveau, noeud = 0, self
        while noeud._parent is not None:
            niveau, noeud = niveau + 1, noeud._parent
        return niveau

    def chemin(self) -> str:
        noms, noeud = [], self
        while noeud is not None:
            noms.append(noeud.nom)
            noeud = noeud._parent
        return SEPARATEUR.join(reversed(noms))
