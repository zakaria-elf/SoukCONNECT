from decimal import Decimal

from soukconnect.remise import RemisePro, RemiseRamadan, SansRemise


def test_sans_remise():
    assert SansRemise().appliquer(Decimal("100")) == Decimal("100")


def test_remise_ramadan():
    assert RemiseRamadan().appliquer(Decimal("100")) == Decimal("85.00")


def test_remise_pro():
    assert RemisePro().appliquer(Decimal("100")) == Decimal("90.00")
