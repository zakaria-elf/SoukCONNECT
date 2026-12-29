from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock as Produit


@pytest.fixture
def contexte():
    client = Client("Youssef", "youssef@example.ma", "Casablanca")
    produit = Produit("ARG-250", "Huile", Decimal("149.90"), 10)
    return Panier(client), produit


def test_ajouter_et_cumuler(contexte):
    panier, p = contexte
    panier.ajouter(p, 2)
    panier.ajouter(p, 3)
    assert panier.quantite_de(p) == 5


def test_nombre_articles_et_sous_total(contexte):
    panier, p = contexte
    panier.ajouter(p, 2)
    assert panier.nombre_articles() == 2
    assert panier.sous_total() == Decimal("299.80")


def test_retirer_toute_la_ligne(contexte):
    panier, p = contexte
    panier.ajouter(p, 2)
    panier.retirer(p)
    assert panier.est_vide()


def test_retirer_quantite(contexte):
    panier, p = contexte
    panier.ajouter(p, 5)
    panier.retirer(p, 2)
    assert panier.quantite_de(p) == 3
    panier.retirer(p, 10)
    assert panier.est_vide()


def test_retirer_absent_leve_keyerror(contexte):
    panier, p = contexte
    with pytest.raises(KeyError):
        panier.retirer(p)


def test_changer_quantite(contexte):
    panier, p = contexte
    panier.ajouter(p, 2)
    panier.changer_quantite(p, 4)
    assert panier.quantite_de(p) == 4


def test_ajouter_depasse_stock(contexte):
    panier, p = contexte
    panier.ajouter(p, 8)
    with pytest.raises(StockInsuffisant):
        panier.ajouter(p, 3)


def test_quantite_negative(contexte):
    panier, p = contexte
    with pytest.raises(QuantiteInvalide):
        panier.ajouter(p, -1)


def test_panier_ne_reserve_pas(contexte):
    panier, p = contexte
    panier.ajouter(p, 4)
    assert p.stock == 10


def test_vider(contexte):
    panier, p = contexte
    panier.ajouter(p)
    panier.vider()
    assert panier.est_vide()
