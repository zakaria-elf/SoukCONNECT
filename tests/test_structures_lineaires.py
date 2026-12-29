from decimal import Decimal

import pytest

from soukconnect.actions_panier import (
    AjouterArticle,
    ChangerQuantite,
    Historique,
    RetirerArticle,
)
from soukconnect.catalogue import Catalogue, ProduitIntrouvable
from soukconnect.client import Client
from soukconnect.commande import Commande, StatutCommande
from soukconnect.cooperative import Cooperative
from soukconnect.file_commandes import FileChainee, FileCommandes, FileVide
from soukconnect.paiement import PaiementLivraison
from soukconnect.panier import Panier
from soukconnect.pile import Pile, PileVide
from soukconnect.produit import ProduitEnStock


def test_pile_lifo():
    pile = Pile[str]()
    pile.empiler("a")
    pile.empiler("b")
    assert pile.sommet() == "b"
    assert pile.depiler() == "b"
    assert len(pile) == 1


def test_pile_vide():
    pile = Pile[str]()
    with pytest.raises(PileVide):
        pile.depiler()
    with pytest.raises(PileVide):
        pile.sommet()


def test_file_chainee_fifo():
    file = FileChainee[int]()
    file.enfiler(1)
    file.enfiler(2)
    assert file.tete() == 1
    assert file.defiler() == 1
    assert file.defiler() == 2


def test_file_chainee_se_vide_proprement():
    file = FileChainee[int]()
    file.enfiler(1)
    assert file.defiler() == 1
    assert file.est_vide()
    assert len(file) == 0
    with pytest.raises(FileVide):
        file.defiler()


def test_file_commandes_rejete_en_attente():
    client = Client("Youssef", "y@ex.ma", "Casablanca")
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 2)
    panier = Panier(client)
    panier.ajouter(produit)
    commande = Commande.depuis_panier(panier)
    with pytest.raises(ValueError):
        FileCommandes().ajouter(commande)


def test_file_commandes_fifo_et_position():
    file = FileCommandes()
    client = Client("Youssef", "y@ex.ma", "Casablanca")
    commandes = []
    for i in range(2):
        produit = ProduitEnStock(f"ARG-{i:03d}", f"Produit {i}", Decimal("100"), 2)
        panier = Panier(client)
        panier.ajouter(produit)
        commande = Commande.depuis_panier(panier)
        commande.payer(PaiementLivraison())
        assert commande.statut == StatutCommande.PAYEE
        file.ajouter(commande)
        commandes.append(commande)
    assert file.consulter() == commandes[0]
    assert file.position(commandes[1].numero) == 2
    assert file.prochaine() == commandes[0]
    assert len(file) == 1


def test_historique_ajouter_annuler_retablir():
    panier = Panier(Client("Y", "y@ex.ma", "Rabat"))
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10)
    historique = Historique()
    historique.executer(AjouterArticle(panier, produit, 2))
    assert panier.quantite_de(produit) == 2
    assert historique.annuler() is not None
    assert panier.quantite_de(produit) == 0
    assert historique.retablir() is not None
    assert panier.quantite_de(produit) == 2


def test_historique_retirer_article():
    panier = Panier(Client("Y", "y@ex.ma", "Rabat"))
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10)
    panier.ajouter(produit, 3)
    historique = Historique()
    historique.executer(RetirerArticle(panier, produit))
    assert panier.est_vide()
    historique.annuler()
    assert panier.quantite_de(produit) == 3


def test_historique_changer_quantite():
    panier = Panier(Client("Y", "y@ex.ma", "Rabat"))
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10)
    panier.ajouter(produit, 2)
    historique = Historique()
    historique.executer(ChangerQuantite(panier, produit, 5))
    assert panier.quantite_de(produit) == 5
    historique.annuler()
    assert panier.quantite_de(produit) == 2
    historique.retablir()
    assert panier.quantite_de(produit) == 5


def test_nouvelle_action_efface_retablissement():
    panier = Panier(Client("Y", "y@ex.ma", "Rabat"))
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 10)
    historique = Historique()
    historique.executer(AjouterArticle(panier, produit, 1))
    historique.annuler()
    assert historique.peut_retablir()
    historique.executer(AjouterArticle(panier, produit, 2))
    assert not historique.peut_retablir()


def test_catalogue_trouver_retirer_index_cooperative():
    coop = Cooperative("Mogador", "Essaouira")
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 5, coop)
    catalogue = Catalogue()
    catalogue.ajouter(produit)
    assert catalogue.trouver("ARG-250") is produit
    assert "ARG-250" in catalogue
    assert catalogue.par_cooperative("Mogador") == [produit]
    assert catalogue.retirer("ARG-250") is produit
    assert len(catalogue) == 0


def test_catalogue_introuvable_et_doublon():
    catalogue = Catalogue()
    with pytest.raises(ProduitIntrouvable):
        catalogue.trouver("ZZZ-99")
    produit = ProduitEnStock("ARG-250", "Huile", Decimal("100"), 5)
    catalogue.ajouter(produit)
    with pytest.raises(ValueError):
        catalogue.ajouter(produit)
