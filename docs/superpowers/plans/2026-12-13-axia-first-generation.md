# AXIA — Première génération Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Préparer progressivement AXIA ID, AXIA CENTRAL, AXIA MARKET et AXIA FINANCE sur un socle commun modulaire.

**Architecture:** Identité et services communs partagés, domaines commerciaux et financiers séparés, portail central connecté. Les interfaces existantes en JavaScript natif sont conservées; le backend est introduit seulement après validation des contrats et sources API.

**Tech Stack:** HTML, CSS, JavaScript ES modules, Node.js >=20, node:test, GitHub Actions. Dépendances minimales; backend et fournisseur d'identité à sélectionner après cadrage.

**Spec:** `docs/superpowers/specs/2026-12-13-axia-unified-platforms-design.md`

## Global Constraints

- Travailler sur `axia/global-preparation-v1`; ne pas modifier `main`.
- Respecter `AGENTS.md`, `docs/INTEGRATION-API.md` et `docs/SECURITY-BASELINE.md`.
- Ne pas inventer les routes API historiques.
- Aucun secret ou jeton privé dans le frontend.
- Paiements, transferts, soldes, trading et opérations réelles restent désactivés.
- Les données de démonstration doivent être explicitement signalées.
- Chaque fonctionnalité doit être couverte par des tests et documentée.

## Review Focus

- Session absente ou expirée : accès privé refusé et retour vers la connexion.
- Utilisateur sans permission : accès refusé côté serveur, même si l'interface affiche un lien.
- Tentative d'activer une opération financière sans validation : refus par défaut.
- Entrées malformées et contenu utilisateur : validation et échappement, sans injection HTML.
- Erreur réseau ou service indisponible : état explicite, aucune fausse confirmation de transaction.

---

### Task 1: AXIA ID — contrat d'identité et autorisation

**Files:**
- Create: `docs/identity/AXIA-ID-CONTRACT.md`
- Create: `tests/identity-contract.test.mjs`
- Create: `src/identity/permissions.js`

**Interfaces:**
- Produces: `hasPermission(principal, permission)` retourne un booléen; `principal` porte un tableau de permissions explicites.
- Aucun stockage de mot de passe ni génération de jeton d'authentification dans le navigateur.

- [ ] Écrire les tests pour accès autorisé, permission absente, principal nul et permission inconnue.
- [ ] Exécuter `npm test` et vérifier l'échec initial attendu.
- [ ] Implémenter le contrôle pur `hasPermission` sans prétendre remplacer une autorisation backend.
- [ ] Relancer `npm test` et vérifier tous les tests.
- [ ] Documenter les responsabilités du futur fournisseur d'identité et les exigences MFA/session.

### Task 2: AXIA CENTRAL — portail de compte unifié

**Files:**
- Modify: `src/content.js`
- Modify: `src/app.js`
- Modify: `index.html`
- Create: `tests/central-navigation.test.mjs`

**Interfaces:**
- Le catalogue expose AXIA CENTRAL, AXIA FINANCE et AXIA MARKET comme trois produits de première génération.
- Les états d'accès sont explicites : préparation, disponible après connexion, indisponible.

- [ ] Écrire les tests de présence des trois plateformes et de leurs liens.
- [ ] Vérifier que les tests échouent avant modification.
- [ ] Ajouter la navigation centrale et les états de session de démonstration clairement étiquetés.
- [ ] Vérifier les routes inconnues et le comportement mobile existant.
- [ ] Exécuter `npm test` et `npm run check`.

### Task 3: AXIA MARKET — parcours marketplace d'intermédiation

**Files:**
- Create: `apps/axia-market/index.html`
- Create: `apps/axia-market/app.js`
- Create: `apps/axia-market/styles.css`
- Create: `tests/marketplace.test.mjs`
- Modify: `src/content.js`, `src/app.js`

**Interfaces:**
- Parcours de préparation : recherche, filtres, catégories, fiche produit, espace vendeur, panier local non transactionnel.
- Aucune fiche produit ni aucun prix réel n'est inventé; catalogue vide tant que la source officielle n'est pas importée.
- Les commandes et paiements restent en démonstration non persistante.

- [ ] Tester la recherche, le catalogue vide, l'échappement des données et le blocage du paiement.
- [ ] Vérifier l'échec des tests avant l'implémentation.
- [ ] Construire l'interface responsive et ses états vides.
- [ ] Exécuter tous les tests et les contrôles projet.

### Task 4: AXIA FINANCE — espace financier préparatoire

**Files:**
- Create: `apps/axia-finance/index.html`
- Create: `apps/axia-finance/app.js`
- Create: `apps/axia-finance/styles.css`
- Create: `docs/finance/REGULATORY-GATES.md`
- Create: `tests/finance-safety.test.mjs`
- Modify: `src/content.js`, `src/app.js`

**Interfaces:**
- Modules visibles : banque, wallet, paiements, bourse, trading, investissement.
- Chaque module affiche son état : préparation, partenaire à valider, autorisation à vérifier ou indisponible.
- Toute action de transaction réelle est absente ou désactivée.

- [ ] Tester que les modules sont étiquetés et que les opérations réelles sont désactivées.
- [ ] Vérifier l'échec des tests avant l'implémentation.
- [ ] Construire l'interface informative sans faux soldes, prix ou confirmations.
- [ ] Documenter les informations réglementaires à fournir par pays et activité.
- [ ] Exécuter tous les tests et les contrôles projet.

### Task 5: Contrôle de cohérence et livraison

**Files:**
- Modify: `README.md`
- Modify: `docs/DELIVERY-ROADMAP.md`
- Modify: `.github/workflows/quality.yml` uniquement si nécessaire.

- [ ] Vérifier les liens internes des quatre espaces.
- [ ] Exécuter `npm test` et `npm run check`.
- [ ] Vérifier l'absence de secrets et de fausses opérations financières.
- [ ] Ouvrir une PR de préparation avec résumé, risques, tests et captures.
- [ ] Ne pas fusionner ni déployer sans validation humaine.

## Vérification finale

Commandes obligatoires : `npm test` et `npm run check`. Les résultats doivent être enregistrés dans la PR; aucun statut CI ne sera déclaré réussi sans preuve du workflow.
