from decimal import Decimal

import pytest

from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.produit import ProduitEnStock as Produit


def test_constructeur_et_properties():
    p = Produit("ARG-250", "  Huile d'argan  ", Decimal("149.90"), 20)
    assert p.sku == "ARG-250"
    assert p.nom == "Huile d'argan"
    assert p.prix == Decimal("149.90")
    assert p.stock == 20


def test_sku_invalide():
    with pytest.raises(ValueError):
        Produit("bad", "Huile", Decimal("10"), 1)


def test_prix_decimal_positif():
    with pytest.raises(TypeError):
        Produit("ARG-250", "Huile", 10.0, 1)
    with pytest.raises(ValueError):
        Produit("ARG-250", "Huile", Decimal("0"), 1)


def test_reserver_liberer_reapprovisionner():
    p = Produit("ARG-250", "Huile", Decimal("149.90"), 2)
    p.reserver(1)
    assert p.stock == 1
    p.liberer(1)
    assert p.stock == 2
    p.reapprovisionner(3)
    assert p.stock == 5


def test_stock_insuffisant():
    p = Produit("ARG-250", "Huile", Decimal("149.90"), 1)
    with pytest.raises(StockInsuffisant) as exc:
        p.reserver(2)
    assert exc.value.sku == "ARG-250"
    assert p.stock == 1


@pytest.mark.parametrize("q", [0, -1, True, 1.5])
def test_quantite_invalide(q):
    p = Produit("ARG-250", "Huile", Decimal("149.90"), 5)
    with pytest.raises(QuantiteInvalide):
        p.reserver(q)


def test_egalite_et_hash_par_sku():
    a = Produit("ARG-250", "A", Decimal("10"), 1)
    b = Produit("ARG-250", "B", Decimal("20"), 2)
    assert a == b
    assert hash(a) == hash(b)
