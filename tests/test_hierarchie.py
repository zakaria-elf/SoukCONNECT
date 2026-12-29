from abc import ABC
from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import Commande
from soukconnect.panier import Panier
from soukconnect.produit import (
    Produit,
    ProduitEnStock,
    ProduitNumerique,
    ProduitSurMesure,
)


def test_produit_est_abstrait():
    assert issubclass(Produit, ABC)
    with pytest.raises(TypeError):
        Produit("ABC-12", "Test", Decimal("10"))


def test_produit_en_stock():
    p = ProduitEnStock("ARG-250", "Huile", Decimal("149.90"), 20)
    assert p.poids_kg == Decimal("1")
    assert p.delai_livraison_jours() == 3
    assert p.valeur_stock() == Decimal("2998.00")


def test_produit_sur_mesure():
    p = ProduitSurMesure("TAP-01", "Tapis", Decimal("500"), 5, Decimal("4"))
    assert p.est_disponible(100)
    assert p.delai_livraison_jours() == 8
    assert p.poids_kg == Decimal("4")


def test_produit_numerique():
    p = ProduitNumerique("ATD-01", "Atelier", Decimal("120"))
    assert p.poids_kg == Decimal("0")
    assert p.delai_livraison_jours() == 0
    assert p.valeur_stock() == Decimal("0")


def test_substitution_de_liskov():
    client = Client("Youssef", "youssef@example.ma", "Casablanca")
    produits = [
        ProduitEnStock("ARG-250", "Huile", Decimal("100"), 5),
        ProduitSurMesure("TAP-01", "Tapis", Decimal("100"), 2, Decimal("3")),
        ProduitNumerique("ATD-01", "Atelier", Decimal("100")),
    ]
    for produit in produits:
        panier = Panier(client)
        panier.ajouter(produit)
        commande = Commande.depuis_panier(panier)
        assert commande.poids_kg() >= Decimal("0")
        assert commande.delai_livraison_jours() >= 0
