from decimal import Decimal

import pytest

from soukconnect.exceptions import PaiementRefuse
from soukconnect.paiement import (
    PaiementCarte,
    PaiementLivraison,
    PaiementMobile,
    PaiementVirement,
    PasserelleSimulee,
)


def test_carte_valide_luhn():
    passerelle = PasserelleSimulee()
    carte = PaiementCarte("4111 1111 1111 1111", passerelle)
    recu = carte.payer(Decimal("100"))
    assert recu.encaisse
    assert passerelle.operations == [("tok-1111", Decimal("100"))]


def test_carte_refusee():
    passerelle = PasserelleSimulee(Decimal("50"))
    carte = PaiementCarte("4111 1111 1111 1111", passerelle)
    with pytest.raises(PaiementRefuse):
        carte.payer(Decimal("100"))


def test_virement():
    recu = PaiementVirement().payer(Decimal("100"))
    assert recu.moyen == "Virement bancaire"
    assert not recu.encaisse


def test_paiement_livraison():
    recu = PaiementLivraison().payer(Decimal("100"))
    assert recu.reference == "À encaisser par le livreur"
    with pytest.raises(PaiementRefuse):
        PaiementLivraison().payer(Decimal("3001"))


def test_mobile():
    recu = PaiementMobile("0612345678").payer(Decimal("100"))
    assert recu.moyen == "Paiement mobile"
    assert recu.encaisse
