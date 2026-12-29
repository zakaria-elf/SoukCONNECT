"""Benchmark TP5 : filtre linéaire, ABR et liste triée avec bisect."""

from __future__ import annotations

import argparse
import bisect
import csv
import random
import statistics
import timeit
from decimal import Decimal
from pathlib import Path

import matplotlib.pyplot as plt

from soukconnect.arbre_prix import ArbrePrix, filtrer_lineaire
from soukconnect.produit import ProduitNumerique

TAILLES = [1_000, 10_000, 100_000]
REPETITIONS = 5
NOMBRE_FOURCHEttes = 20


def sku_numero(i: int) -> str:
    bloc, numero = divmod(i, 10_000)
    lettres = "".join(chr(ord("A") + (bloc // 26**k) % 26) for k in (2, 1, 0))
    return f"{lettres}-{numero:04d}"


def produits_aleatoires(n: int) -> list[ProduitNumerique]:
    aleatoire = random.Random(42)
    return [
        ProduitNumerique(
            sku_numero(i),
            f"Produit {i}",
            Decimal(str(aleatoire.randint(1, 200000) / 100)),
        )
        for i in range(n)
    ]


def mediane_mesure(fonction, nombre: int = 1) -> float:
    durees = timeit.repeat(fonction, number=nombre, repeat=REPETITIONS)
    return statistics.median(durees) / nombre * 1000


def benchmark() -> list[list[int | float | str]]:
    lignes: list[list[int | float | str]] = []
    aleatoire = random.Random(123)

    for n in TAILLES:
        produits = produits_aleatoires(n)
        arbre = ArbrePrix()
        for produit in produits:
            arbre.inserer(produit)

        fourchettes = []
        for _ in range(NOMBRE_FOURCHEttes):
            debut = Decimal(str(aleatoire.randint(5000, 150000) / 100))
            fourchettes.append((debut, debut + Decimal("50")))

        def mesurer_lineaire(
            produits=produits,
            fourchettes=fourchettes,
        ) -> None:
            for minimum, maximum in fourchettes:
                _ = filtrer_lineaire(produits, minimum, maximum)

        def mesurer_arbre(
            arbre=arbre,
            fourchettes=fourchettes,
        ) -> None:
            for minimum, maximum in fourchettes:
                _ = arbre.rechercher_intervalle(minimum, maximum)

        temps_lineaire = mediane_mesure(mesurer_lineaire)
        temps_arbre = mediane_mesure(mesurer_arbre)

        prix = sorted(produit.prix for produit in produits)

        def rechercher_bisect(
            prix=prix,
            fourchettes=fourchettes,
        ) -> None:
            for minimum, maximum in fourchettes:
                gauche = bisect.bisect_left(prix, minimum)
                droite = bisect.bisect_right(prix, maximum)
                _ = prix[gauche:droite]

        temps_bisect = mediane_mesure(rechercher_bisect)
        lignes.append([n, arbre.hauteur(), temps_lineaire, temps_arbre, temps_bisect])

    return lignes


def afficher_et_ecrire(lignes: list[list[int | float | str]]) -> None:
    entete = ["n", "hauteur de l'arbre", "linéaire (ms)", "arbre (ms)", "bisect (ms)"]
    print(" | ".join(f"{titre:>20}" for titre in entete))
    for ligne in lignes:
        print(" | ".join(f"{valeur:>20}" for valeur in ligne))

    dossier = Path("docs/mesures")
    dossier.mkdir(parents=True, exist_ok=True)
    csv_chemin = dossier / "resultats_tp5.csv"
    with csv_chemin.open("w", newline="", encoding="utf-8") as fichier:
        ecrivain = csv.writer(fichier)
        ecrivain.writerow(entete)
        ecrivain.writerows(lignes)

    tailles = [int(ligne[0]) for ligne in lignes]
    plt.figure(figsize=(8, 5))
    for index, titre in enumerate(entete[2:], start=2):
        plt.loglog(tailles, [float(ligne[index]) for ligne in lignes], marker="o", label=titre)
    plt.xlabel("Nombre de produits (échelle logarithmique)")
    plt.ylabel("Temps médian (ms)")
    plt.title("Mesures TP5 : filtres de fourchettes de prix")
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig(dossier / "courbe_tp5.png", dpi=150)


def mesure_degeneree(n: int = 100_000) -> int:
    arbre = ArbrePrix()
    for i in range(n):
        arbre.inserer(ProduitNumerique(sku_numero(i), f"Produit {i}", Decimal(i + 1)))
    return arbre.hauteur()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--grand", action="store_true")
    arguments = parser.parse_args()
    global TAILLES
    if arguments.grand:
        TAILLES = [1_000, 10_000, 100_000, 1_000_000]
    lignes = benchmark()
    afficher_et_ecrire(lignes)
    hauteur = mesure_degeneree()
    print(f"Hauteur d'un arbre dégénéré à 100 000 nœuds : {hauteur}")


if __name__ == "__main__":
    main()
