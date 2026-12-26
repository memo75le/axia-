# AXIA — Hiérarchie des agents

## Structure
SANDRA (AG-001) supervise 27 orchestrateurs logiques : 20 orchestrateurs de plateformes MP01–MP20 et 7 orchestrateurs transversaux. Les 56 systèmes AXIA 00–55 reçoivent chacun un agent de domaine. Les 20 profils métier de plateforme existants sont conservés comme sous-agents métier.

Les postes/emplois et compétences rares disposent de profils modèles. Les instances individuelles seront générées à partir de taxonomies sourcées, plutôt que d'inventer des milliers de postes ou des compétences fictives.

## Niveaux
1. SANDRA / AG-001 : supervision, arbitrage et escalade.
2. 27 orchestrateurs : 20 plateformes et 7 fonctions transversales.
3. 56 agents de domaine : systèmes 00 à 55.
4. Agents métier : 20 profils MP01–MP20 et leurs métiers recensés.
5. Agents poste/emploi : modèle de décomposition métier → poste → tâches.
6. Spécialistes de compétences rares : créés après documentation, sources et évaluations.

## Fonctions transversales
Architecture ; IA et données ; sécurité et conformité ; produit et expérience ; qualité et fiabilité ; infrastructure et opérations ; entreprise et gouvernance.

## Règles de vérité
- Tous les nouveaux profils portent le statut `SCAFFOLD_ONLY`.
- Un fichier de profil ne signifie pas qu'un modèle est téléchargé, qu'un agent est lancé ou qu'un runtime est connecté.
- Les compétences rares exigent provenance, évaluation et score de confiance.
- Les décisions réglementées, financières, médicales, de sécurité et à fort impact nécessitent une validation humaine.
- Les paiements réels, déploiements, dépenses, secrets et actions irréversibles restent hors du périmètre des squelettes.

## Sources
Référentiels AXIA Notion : registre des 54 agents, arborescence détaillée 00–55 et modules métier mondiaux. Registre GitHub MP01–MP20 sur la branche de base.
