
# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Binôme

| Nom | Compte GitHub | Rôle au TP |
|---|---|---|
| Zakaria El Fadili | @zakaria-elf | Pilote |
| Prof M.Lakhdissi | @mlakhdissi | Copilote |

## Installer le projet

```bash
git clone https://github.com/zakaria-elf/SoukCONNECT.git
cd SoukCONNECT
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Vérifier la qualité du code

```bash
ruff check .
ruff format --check .
```

## Structure du dépôt

```text
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web
docs/          conception et documentation
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git
- [ ] TP2 · Modèle objet
- [ ] TP3 · Héritage et interfaces
- [ ] TP4 · Structures linéaires
- [ ] TP5 · Arbres et complexité
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA

## Contribution

Ce projet est réalisé en collaboration dans le cadre du module M114.

Les contributions sont proposées via des branches Git et des Pull Requests afin de faciliter la revue du code et le travail collaboratif.
