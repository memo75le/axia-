# Journal des modifications — AXIA Imperium Kimia Global

Format inspiré de Keep a Changelog. Dates en UTC.

## [Non publié]

### Documentation
- Audit de complétude du 29/12/2026 : ajout des fichiers de référence manquants à la racine
  (`CONTRIBUTING.md`, `SECURITY.md`, `LICENSE`, `CHANGELOG.md`, `docs/README.md`,
  `docs/status/COMPLETION-AUDIT-2026-12-29.md`).
- `docs/README.md` : carte des documents de référence.
- `platforms/README.md` et `src/README.md` : cartes des dossiers correspondants.

### Audit de coquilles
- `scripts/fill-shells/fill_shells.py` et workflow associé (PR #67) : 529 fichiers encore marqués
  `AXIA SCAFFOLD ONLY` remplacés par des coquilles de référence honnêtes, sans logique métier.

### Corrections
- PR #62 : workflow scaffold n'écrit plus directement sur `main` ; numérotation des dossiers 09,
  10, 11, 13 alignée sur le registre.
- PR #26 : les logos MP01–MP20 restent affichés quand l'API du catalogue répond.
- PR #12 : `assessConnector()` distingue configuration et disponibilité.
- PR #65 : socle C++ natif (moteur de paramètres, invariants du grand livre, générateur de
  gabarit 86 000 paramètres).
- PR #66 : rapport CI (`docs/status/TEST_REPORT.md`) et rafraîchissement d'état.

## [0.1.0] — fondations
- Socle FastAPI, registre MP01–MP20, prototypes sandbox MP01/MP14/MP16, gateway KIMIA LLM,
  catalogue public, workflows CI.
