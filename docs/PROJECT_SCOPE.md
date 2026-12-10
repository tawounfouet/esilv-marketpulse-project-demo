
# MarketPulse - Cahier des charges initial

- **Statut :** PROPOSITION À VALIDER PAR L'ÉQUIPE ET L'INTERVENANT
- **Date :** 10 décembre 2026
- **Référence :** Cadrage commun du projet final MarketPulse V2 du 7 décembre 2026
- **Dépôt :** https://github.com/tawounfouet/esilv-marketpulse-project-demo
- **Issue de création :** https://github.com/tawounfouet/esilv-marketpulse-project-demo/issues/1

## 1. Équipe, responsabilités et validation

- Référent de l'équipe : **à confirmer**.
- Membres et identifiants GitHub : **à compléter**.
- Intervenant chargé de valider le cadrage : **à confirmer**.
- Date de validation : **non validée à ce jour**.
- Développeur Issue #1 : `@tawounfouet`.
- Reviewer Issue #1 : `@MathieuAH`.

Les responsables des autres Issues figurent dans le backlog GitHub. Le reviewer d'une PR doit être différent de son développeur.

## 2. Question financière et public cible

**Question à préciser par l'équipe :** comment deux instruments d'un même univers se comportent-ils par rapport à un indice de référence sur la même période ?

Public cible : étudiants et utilisateurs souhaitant visualiser des performances historiques comparables, sans que cela constitue un conseil d'investissement.

## 3. Univers financier à faire valider

- Indice de référence (un seul) : **à choisir** parmi S&P 500, NASDAQ ou CAC 40.
- Instrument A : **à choisir**.
- Instrument B : **à choisir** et distinct de A.
- Tickers, place de cotation et justification du rattachement à l'indice : **à documenter**.
- Exclusion : AAPL/Apple ne peut pas faire partie des deux instruments du projet final.

Exemple illustratif non validé : NASDAQ + MSFT + NVDA. Cet exemple ne constitue pas le choix définitif de l'équipe.

## 4. Sources et hypothèses

- Source envisagée : Yahoo Finance via Python (`yfinance`). Bloomberg reste conditionné à un accès autorisé.
- Période cible : historique d'un an, dates de début et fin **à confirmer**.
- Fréquence cible : quotidienne, identique pour les trois séries.
- Champ de prix : cours ajusté ou cours comparable, décision **à documenter**.
- Calendriers : conserver les dates communes et expliciter les dates manquantes et jours non cotés.
- Tests : fixtures locales déterministes ; ne pas présenter des données d'exemple comme LIVE.

## 5. Traitements analytiques attendus

- Contrôle des types, doublons et valeurs absentes.
- Alignement des trois séries sur les dates communes.
- Rendement simple journalier : `P_t / P_(t-1) - 1`.
- Indice normalisé en base 100 : `100 * P_t / P_0`.
- Performance cumulée de chaque instrument et de l'indice sur la même période.
- Performance relative des instruments A et B par rapport au benchmark, exprimée en points de pourcentage si calculée par différence de rendements en %.

La politique des prix ajustés, des observations initiales et des données manquantes sera précisée avant les calculs.

## 6. Application Dash prévue

- Identification explicite des deux instruments et du benchmark.
- Graphique comparatif des trois courbes en base 100.
- KPI de performance avec période et unités visibles.
- Au moins une interaction utile, comme le choix d'une période ou d'une métrique.
- Messages explicites pour les données absentes ou les erreurs de téléchargement.

**État Issue #1 :** seul un écran de démarrage technique est livré ; la réalisation de ce dashboard appartient aux Issues #7 et #8.

## 7. Structure, installation et validation technique

- Python 3.12, Git/GitHub, environnement virtuel et commandes Linux reproductibles.
- Dossiers `src/data`, `src/analytics`, `src/app`, `scripts`, `tests` et `docs`.
- Installation : `python -m pip install -r requirements.txt`.
- Test initial de configuration : `python -m scripts.check_setup`.
- Lancement initial : `python -m src.app.main`.
- Contrôles de qualité, fixtures et CI à compléter avec les Issues #9 et #10.
- Pas d'identifiants, de secrets ni de dépendance à un fournisseur de données pendant les tests CI.

## 8. Backlog, workflow et preuves

Backlog : https://github.com/tawounfouet/esilv-marketpulse-project-demo/issues

Pour chaque Issue : besoin et critères d'acceptation, développeur, reviewer, branche dédiée, commits significatifs, PR associée, exécution des vérifications et revue technique avant merge.

**Pour l'Issue #1 :** branche `feature/issue-1-project-setup`, reviewer `@MathieuAH`, PR à créer après vérifications locales. Le numéro de PR et la preuve de review seront renseignés après leur réalisation.

## 9. Risques, dépendances et hors périmètre

- Disponibilité et structure variables des données Yahoo Finance.
- Écarts entre calendriers de cotation des actifs et du benchmark.
- Accès externes non garanti en CI.
- Déploiement, Docker et infrastructure complexe non requis.
- Volatilité, Sharpe, corrélation et drawdown : compléments facultatifs.

## 10. Checklist de décisions à confirmer

- [ ] Valider l'indice et les deux instruments avec l'intervenant.
- [ ] Valider les tickers, la place de cotation et l'univers commun.
- [ ] Définir les dates exactes et le champ de prix retenu.
- [ ] Documenter le traitement des dates et données manquantes.
- [ ] Confirmer la composition de l'équipe, les droits et les reviewers.
- [ ] Confirmer les exigences finales Ruff/pytest/CI/tag avec l'équipe pédagogique.
- [ ] Confirmer date de remise, modalités de présentation et critères de notation.
