import random
from decimal import Decimal

import pytest

from soukconnect.arbre_prix import ArbrePrix, filtrer_lineaire
from soukconnect.categories import Categorie
from soukconnect.produit import ProduitEnStock, ProduitNumerique


def produits_test():
    data = [
        ("ARG-250", "Huile", "149.90", 2),
        ("AML-310", "Amlou", "89.00", 1),
        ("TAP-01", "Tapis", "220.00", 1),
    ]
    return [ProduitEnStock(sku, nom, Decimal(prix), stock) for sku, nom, prix, stock in data]


def arbre_test():
    arbre = ArbrePrix()
    for produit in produits_test():
        arbre.inserer(produit)
    return arbre


def test_arbre_des_categories():
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    argan = terroir.ajouter_sous_categorie("Argan")
    argan.ajouter_sous_categorie("Huiles")
    argan.ajouter_sous_categorie("Amlou")
    decoration = racine.ajouter_sous_categorie("Décoration")
    decoration.ajouter_sous_categorie("Poterie")
    racine.ajouter_sous_categorie("Ateliers en ligne")
    assert racine.nombre_produits() == 0
    assert racine.hauteur() == 3


def test_nombre_produits_arbre_complet():
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    argan = terroir.ajouter_sous_categorie("Argan")
    huiles = argan.ajouter_sous_categorie("Huiles")
    amlou = argan.ajouter_sous_categorie("Amlou")
    decoration = racine.ajouter_sous_categorie("Décoration")
    poterie = decoration.ajouter_sous_categorie("Poterie")
    ateliers = racine.ajouter_sous_categorie("Ateliers en ligne")

    huiles.ajouter_produit(ProduitNumerique("NUM-01", "Huile 1", Decimal("100")))
    huiles.ajouter_produit(ProduitNumerique("NUM-02", "Huile 2", Decimal("110")))
    amlou.ajouter_produit(ProduitNumerique("NUM-03", "Amlou", Decimal("120")))
    poterie.ajouter_produit(ProduitNumerique("NUM-04", "Poterie", Decimal("130")))
    ateliers.ajouter_produit(ProduitNumerique("NUM-05", "Atelier", Decimal("140")))

    assert racine.nombre_produits() == 5
    assert terroir.nombre_produits() == 3
    assert argan.nombre_produits() == 3
    assert poterie.parent is decoration


def test_valeur_stock_recursive():
    racine = Categorie("Catalogue")
    enfant = racine.ajouter_sous_categorie("Argan")
    enfant.ajouter_produit(ProduitEnStock("ARG-250", "Huile", Decimal("100"), 3))
    enfant.ajouter_produit(ProduitEnStock("AML-310", "Amlou", Decimal("50"), 2))
    assert racine.valeur_stock() == Decimal("400")


def test_tous_les_produits_prefixe():
    racine = Categorie("Catalogue")
    racine.ajouter_produit(ProduitNumerique("NUM-01", "Un", Decimal("10")))
    enfant = racine.ajouter_sous_categorie("Argan")
    enfant.ajouter_produit(ProduitNumerique("NUM-02", "Deux", Decimal("20")))
    petit = enfant.ajouter_sous_categorie("Huiles")
    petit.ajouter_produit(ProduitNumerique("NUM-03", "Trois", Decimal("30")))
    assert [p.sku for p in racine.tous_les_produits()] == ["NUM-01", "NUM-02", "NUM-03"]


def test_trouver_par_nom():
    racine = Categorie("Catalogue")
    argan = racine.ajouter_sous_categorie("Argan")
    assert racine.trouver("Argan") is argan
    assert racine.trouver("Absent") is None


def test_profondeur_et_chemin():
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    argan = terroir.ajouter_sous_categorie("Argan")
    huiles = argan.ajouter_sous_categorie("Huiles")
    assert racine.profondeur() == 0
    assert terroir.profondeur() == 1
    assert huiles.profondeur() == 3
    assert huiles.chemin() == "Catalogue › Terroir › Argan › Huiles"


def test_doublon_sous_categorie():
    racine = Categorie("Catalogue")
    racine.ajouter_sous_categorie("Argan")
    with pytest.raises(ValueError):
        racine.ajouter_sous_categorie("Argan")


def test_hauteur_une_feuille():
    assert Categorie("Feuille").hauteur() == 0


def test_parcours_largeur():
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    decor = racine.ajouter_sous_categorie("Décoration")
    terroir.ajouter_sous_categorie("Argan")
    decor.ajouter_sous_categorie("Poterie")
    assert racine.parcours_largeur() == [
        "Catalogue",
        "Terroir",
        "Décoration",
        "Argan",
        "Poterie",
    ]


def test_afficher_arbre():
    racine = Categorie("Catalogue")
    terroir = racine.ajouter_sous_categorie("Terroir")
    argan = terroir.ajouter_sous_categorie("Argan")
    argan.ajouter_sous_categorie("Huiles")
    assert racine.afficher() == ("Catalogue (0)\n  Terroir (0)\n    Argan (0)\n      Huiles (0)")


def test_arbre_prix_minimum_maximum():
    arbre = arbre_test()
    assert arbre.minimum() == Decimal("89.00")
    assert arbre.maximum() == Decimal("220.00")
    assert len(arbre) == 3


def test_arbre_vide():
    arbre = ArbrePrix()
    assert arbre.minimum() is None
    assert arbre.maximum() is None
    assert arbre.hauteur() == 0
    assert arbre.rechercher_intervalle(Decimal("0"), Decimal("100")) == []


def test_recherche_intervalle_triee():
    produits = produits_test()
    arbre = ArbrePrix()
    for produit in produits:
        arbre.inserer(produit)
    resultat = arbre.rechercher_intervalle(Decimal("100"), Decimal("200"))
    assert [p.sku for p in resultat] == ["ARG-250"]


def test_recherche_intervalle_incluse():
    produits = [
        ProduitNumerique(f"ATD-{i:02d}", f"Atelier {i}", Decimal(str(prix)))
        for i, prix in enumerate([50, 100, 150, 200])
    ]
    arbre = ArbrePrix()
    for produit in produits:
        arbre.inserer(produit)
    resultat = arbre.rechercher_intervalle(Decimal("100"), Decimal("150"))
    assert [p.prix for p in resultat] == [Decimal("100"), Decimal("150")]


def test_produit_meme_prix():
    produits = [
        ProduitNumerique("NUM-01", "Un", Decimal("100")),
        ProduitNumerique("NUM-02", "Deux", Decimal("100")),
    ]
    arbre = ArbrePrix()
    for produit in produits:
        arbre.inserer(produit)
    assert arbre.rechercher_intervalle(Decimal("100"), Decimal("100")) == produits


def test_intervalle_inverse():
    assert arbre_test().rechercher_intervalle(Decimal("300"), Decimal("100")) == []


def test_hauteur_arbre_degenere():
    arbre = ArbrePrix()
    for i in range(20):
        arbre.inserer(ProduitNumerique(f"NUM-{i:03d}", f"Produit {i}", Decimal(i + 1)))
    assert arbre.hauteur() == 20


@pytest.mark.parametrize("seed", range(20))
def test_l_arbre_et_le_filtre_lineaire_donnent_le_meme_resultat(seed):
    aleatoire = random.Random(seed)
    produits = [
        ProduitNumerique(f"NUM-{i:04d}", f"Produit {i}", Decimal(str(aleatoire.randint(1, 500))))
        for i in range(200)
    ]
    min_prix = Decimal(str(50 + seed))
    max_prix = Decimal(str(150 + seed))
    arbre = ArbrePrix()
    for produit in produits:
        arbre.inserer(produit)
    attendu = filtrer_lineaire(produits, min_prix, max_prix)
    obtenu = arbre.rechercher_intervalle(min_prix, max_prix)
    assert obtenu == attendu
