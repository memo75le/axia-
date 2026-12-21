---
name: axia-exploratory-qa
description: "Tester un parcours utilisateur de façon exploratoire"
version: 1.0.0
license: MIT
metadata:
  axia_scope: "AXIA development workflow"
  source: "NousResearch/hermes-agent: skills/software-development/dogfood/SKILL.md"
---

# Tester un parcours utilisateur de façon exploratoire

## Quand utiliser
Lorsque la tâche correspond à cette procédure et que le périmètre est autorisé.

## Procédure
Utiliser uniquement une URL et un périmètre explicitement autorisés. Cartographier pages, navigation, formulaires et états vides. Vérifier console, réseau, responsive, clavier, accessibilité et comportements d'erreur. Utiliser des données de test ; ne pas soumettre de paiement ni d'action réelle. Capturer une preuve par anomalie.

## Livrable et garde-fous
Rapport avec URL, préconditions, étapes, attendu, obtenu, preuve, sévérité et reproductibilité. Ne pas qualifier un parcours non testé de fonctionnel.

- Respecter `AGENTS.md`, `docs/SECURITY-BASELINE.md`, les contrats approuvés et les décisions AXIA.
- Ne jamais inventer des API, intégrations, résultats de tests, statuts opérationnels ou approbations.
- Ne jamais fusionner dans `main` ni déployer sans validation humaine.
