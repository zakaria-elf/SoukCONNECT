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

## Couverture et qualité

```bash
python -m pytest --cov --cov-report=term-missing --cov-report=html
ruff check .
ruff format --check .
```

Le rapport HTML est disponible dans `htmlcov/index.html`. La couverture Python doit rester à au moins 80 %.

### TP6 · Résultats

- Couverture initiale vérifiée : 91,25 % (`126 passed`).
- Analyse SonarQube configurée pour GitHub Actions ; les clés doivent être renseignées dans `sonar-project.properties` et le jeton `SONAR_TOKEN` ajouté aux secrets du dépôt.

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
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [x] TP5 · Arbres et complexité
- [x] TP6 · Tests et qualité
- [ ] TP7 · Travail collaboratif
- [ ] TP8 · API web et volet IA
