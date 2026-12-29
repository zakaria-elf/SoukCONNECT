from decimal import Decimal

import pytest

from soukconnect.cooperative import Cooperative
from soukconnect.produit import ProduitEnStock as Produit


def test_cooperative_publication_et_valeur_stock():
    coop = Cooperative("Mogador", "Essaouira")
    p = Produit("ARG-250", "Huile", Decimal("100"), 3, coop)
    coop.publier(p)
    assert coop.produits == (p,)
    assert coop.valeur_stock() == Decimal("300")


def test_produit_appartenant_a_une_autre_cooperative_refuse():
    a = Cooperative("A", "Agadir")
    b = Cooperative("B", "Tiznit")
    p = Produit("ARG-250", "Huile", Decimal("100"), 1, b)
    with pytest.raises(ValueError):
        a.publier(p)


def test_sku_en_double_refuse():
    coop = Cooperative("A", "Agadir")
    p1 = Produit("ARG-250", "Huile", Decimal("100"), 1, coop)
    p2 = Produit("ARG-250", "Autre huile", Decimal("90"), 1, coop)
    coop.publier(p1)
    with pytest.raises(ValueError):
        coop.publier(p2)
