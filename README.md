
# MarketPulse - Projet final ESILV A4

Application pédagogique Python destinée à comparer **deux instruments financiers distincts** et **un indice de référence** sur une période commune. Le travail de l'équipe suit un workflow GitHub traçable : Issue -> branche -> Pull Request -> review -> merge.

> **État du projet : Issue #1 - fondations.** La page Dash actuelle est un écran d'accueil technique. Elle ne contient pas encore de données Yahoo Finance, de graphique financier, de KPI ou de résultat LIVE.

## 1. Prérequis

- Python **3.12** et `pip`
- Git
- Un terminal macOS/Linux ou GitHub Codespaces (terminal Linux)
- Aucun compte Yahoo Finance, token ou secret n'est requis pour lancer le socle initial.

Vérifier la version Python :

```bash
python3 --version
```

## 2. Installation depuis un clone propre

```bash
git clone https://github.com/tawounfouet/esilv-marketpulse-project-demo.git
cd esilv-marketpulse-project-demo
# Pour tester l'Issue #1 avant sa fusion :
git switch feature/issue-1-project-setup
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

> Après la fusion de l'Issue #1, la commande `git switch` vers la branche de fonctionnalité n'est plus nécessaire pour tester `main`. Sur une machine ne possédant pas la commande `python3.12`, installer Python 3.12 avant de poursuivre.

## 3. Vérifier l'environnement

Depuis la racine du dépôt et avec `.venv` activé :

```bash
python -m scripts.check_setup
```

Cette commande confirme que les dépendances sont disponibles et que la page Dash peut être initialisée sans téléchargement de données financières.

## 4. Démarrer l'application

```bash
python -m src.app.main
```

Ouvrir ensuite `http://127.0.0.1:8050` dans le navigateur. Arrêter le serveur avec `Ctrl+C`.

La variable `PORT` peut modifier le port, par exemple `PORT=8051 python -m src.app.main`.

## 5. Arborescence

```text
.
├── .gitignore
├── .python-version
├── README.md
├── requirements.txt
├── pyproject.toml
├── docs/
│   └── PROJECT_SCOPE.md
├── scripts/
│   ├── __init__.py
│   └── check_setup.py
├── src/
│   ├── __init__.py
│   ├── data/
│   │   └── __init__.py
│   ├── analytics/
│   │   └── __init__.py
│   └── app/
│       ├── __init__.py
│       └── main.py
└── tests/  (créé avec un fichier placeholder, à compléter dans l'Issue #9)
```

Les dossiers `src/data`, `src/analytics` et `src/app` sont volontairement simples pour le TD. L'exécution avec `python -m` suppose de lancer les commandes à la racine du dépôt.

## 6. Répartition fonctionnelle

| Issues | Périmètre |
| --- | --- |
| #1 | Fondations, environnement Python et documentation initiale |
| #2-#3 | Acquisition Yahoo Finance, nettoyage et normalisation |
| #4 | Alignement des trois séries temporelles |
| #5-#6 | Rendements, base 100, benchmark et KPI |
| #7-#8 | Dashboard Dash, interactions et gestion des erreurs |
| #9 | Tests déterministes et fixtures locales |
| #10 | Ruff, CI GitHub Actions et reproductibilité finale |

## 7. Spécifications et travail d'équipe

Le cahier des charges initial se trouve dans [`docs/PROJECT_SCOPE.md`](docs/PROJECT_SCOPE.md). Il précise les exigences communes et contient des décisions à valider avant de développer les traitements financiers.

Le dépôt final sera développé par Pull Requests revues par un autre membre de l'équipe. Une Issue n'est fermée qu'après la validation de ses critères d'acceptation et son intégration.

## 8. Limites actuelles

- Aucune récupération de données réelles : acquisition dans l'Issue #2.
- Aucun calcul financier : Issues #4 à #6.
- Aucune visualisation des séries : Issue #7.
- Aucun workflow GitHub Actions : Issue #10.
- Aucun jeu de tests automatisés métier : Issue #9.

Les dépendances dans `requirements.txt` utilisent des plages de versions majeures compatibles. Une stratégie de verrouillage plus stricte pourra être décidée avant la remise finale pour renforcer la reproductibilité exacte.
