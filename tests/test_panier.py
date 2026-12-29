from decimal import Decimal

import pytest

from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.panier import Panier


def test_ajouter_et_cumuler(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.ajouter(huile, 3)
    assert panier.quantite_de(huile) == 5


def test_nombre_articles_et_sous_total(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    assert panier.nombre_articles() == 2
    assert panier.sous_total() == Decimal("299.80")


def test_retirer_toute_la_ligne(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.retirer(huile)
    assert panier.est_vide()


def test_retirer_quantite(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 5)
    panier.retirer(huile, 2)
    assert panier.quantite_de(huile) == 3
    panier.retirer(huile, 10)
    assert panier.est_vide()


def test_retirer_absent_leve_keyerror(youssef, huile):
    panier = Panier(youssef)
    with pytest.raises(KeyError):
        panier.retirer(huile)


def test_changer_quantite(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.changer_quantite(huile, 4)
    assert panier.quantite_de(huile) == 4


def test_ajouter_depasse_stock(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 8)
    with pytest.raises(StockInsuffisant):
        panier.ajouter(huile, 13)


def test_quantite_negative(youssef, huile):
    panier = Panier(youssef)
    with pytest.raises(QuantiteInvalide):
        panier.ajouter(huile, -1)


def test_panier_ne_reserve_pas(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 4)
    assert huile.stock == 20


def test_vider(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile)
    panier.vider()
    assert panier.est_vide()
