from decimal import Decimal

import pytest

from soukconnect.client import Client
from soukconnect.commande import TRANSITIONS, Commande, StatutCommande
from soukconnect.exceptions import PanierVide, StockInsuffisant, TransitionInterdite
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock as Produit


@pytest.fixture
def contexte():
    client = Client("Youssef", "youssef@example.ma", "Casablanca")
    p1 = Produit("ARG-250", "Huile", Decimal("149.90"), 20)
    p2 = Produit("TAP-01", "Tapis", Decimal("89.00"), 12)
    panier = Panier(client)
    return client, p1, p2, panier


def test_depuis_panier_reserve_et_vide(contexte):
    client, p1, p2, panier = contexte
    panier.ajouter(p1, 2)
    panier.ajouter(p2)
    commande = Commande.depuis_panier(panier)
    assert p1.stock == 18
    assert p2.stock == 11
    assert panier.est_vide()
    assert commande.client == client


def test_panier_vide(contexte):
    _, _, _, panier = contexte
    with pytest.raises(PanierVide):
        Commande.depuis_panier(panier)


def test_reservation_tout_ou_rien(contexte):
    _, p1, p2, panier = contexte
    panier.ajouter(p1, 2)
    panier.ajouter(p2)
    p2._stock = 0
    with pytest.raises(StockInsuffisant):
        Commande.depuis_panier(panier)
    assert p1.stock == 20


def test_prix_fige(contexte):
    _, p1, _, panier = contexte
    panier.ajouter(p1)
    commande = Commande.depuis_panier(panier)
    p1.prix = Decimal("200")
    assert commande.lignes[0].prix_unitaire == Decimal("149.90")


def test_montants(contexte):
    client, p1, p2, panier = contexte
    panier.ajouter(p1, 2)
    panier.ajouter(p2)
    commande = Commande.depuis_panier(panier)
    assert commande.sous_total() == Decimal("388.80")
    assert commande.frais_livraison() == Decimal("35")
    assert commande.total() == Decimal("423.80")


def test_livraison_gratuite_au_dela_du_seuil(contexte):
    client, p1, p2, panier = contexte
    p1.prix = Decimal("300")
    panier.ajouter(p1, 2)
    commande = Commande.depuis_panier(panier)
    assert commande.frais_livraison() == Decimal("0")


def test_cycle_de_vie(contexte):
    _, p1, _, panier = contexte
    panier.ajouter(p1)
    commande = Commande.depuis_panier(panier)
    commande.payer(PaiementLivraison())
    commande.expedier()
    commande.livrer()
    assert commande.statut == StatutCommande.LIVREE
    assert commande.historique[-1] == StatutCommande.LIVREE


def test_transition_interdite(contexte):
    _, p1, _, panier = contexte
    panier.ajouter(p1)
    commande = Commande.depuis_panier(panier)
    with pytest.raises(TransitionInterdite):
        commande.expedier()


def test_annulation_remet_le_stock(contexte):
    _, p1, _, panier = contexte
    panier.ajouter(p1, 3)
    commande = Commande.depuis_panier(panier)
    commande.annuler()
    assert p1.stock == 20


def test_table_transitions():
    assert StatutCommande.PAYEE in TRANSITIONS[StatutCommande.EN_ATTENTE]
