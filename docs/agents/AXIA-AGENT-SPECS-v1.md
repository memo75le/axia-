# AXIA — spécification de contrôle des 54 agents (v1)

**Périmètre :** AG-001 à AG-054, catalogue historique du dépôt.  
**Source primaire des identités et missions :** `backend/app/core/agent_catalog.py`.  
**Registre de contrôle :** `agents/registry/agent-controls.json`.  
**État d'exécution :** `NOT_CONNECTED` — cette spécification ne démarre ni ne connecte d'agent.

## 1. Objet

Fournir une fiche de contrôle cohérente à chaque agent historique, sans remplacer les profils existants, les 20 profils métier de plateforme, les 27 orchestrateurs ni les 56 profils de domaine. Les 54 agents sont une liste de rôles historiques distincte de ces autres couches.

## 2. Séparation consultation / action

- **Consultation :** recherche, analyse, explication, synthèse et préparation de recommandations. Aucun effet externe.
- **Action :** rôle pouvant préparer ou proposer une opération sur un système ou un processus. Le classement « action » décrit le rôle visé ; il ne constitue pas une permission et n'autorise aucune exécution.

Répartition actuelle du registre : **36 profils consultation** et **18 profils action**. Cette catégorisation est une classification de conception fondée sur les noms et missions du catalogue existant ; elle ne constitue pas une délégation de pouvoir métier.

## 3. Politique d'accès par défaut

Pour les 54 profils, les tableaux `data_access`, `tools` et `permissions` sont volontairement vides. Il n'existe donc aucun accès implicite aux données, aucun outil autorisé et aucune permission d'exécution.

L'accès futur devra être accordé explicitement par un propriétaire humain autorisé, au moyen de permissions côté serveur, limitées au besoin, vérifiables et révocables. Un agent ne peut jamais s'accorder ou s'élargir ses droits.

## 4. Limites et escalade humaine

Toute action financière, paiement, transfert, crédit, investissement, opération réglementée, modification d'identité ou de droits, gestion de secrets, changement de production, publication, communication externe, suppression ou opération irréversible doit être bloquée jusqu'à obtention d'une validation humaine explicite et authentifiée.

L'escalade va au propriétaire AXIA ou au responsable humain désigné du domaine. Tant que l'approbateur et le mécanisme d'approbation ne sont pas configurés, l'action reste bloquée. Une approbation doit être liée à la demande précise et à l'action précise ; une approbation générale ne vaut pas autorisation permanente.

## 5. Données et confidentialité

- Commencer par des données publiques, synthétiques ou explicitement autorisées.
- Respecter le cloisonnement par organisation, finalité et rôle.
- Ne pas copier de données personnelles, financières, de santé, d'identifiants ou de secrets dans les tests, exemples ou commits.
- Les sources, leur propriétaire, leur classification, leur base légale/consentement et leur durée de conservation doivent être définis avant connexion.
- Aucune durée de conservation n'est inventée dans cette spécification ; elle doit être validée par le responsable compétent.

## 6. Journalisation obligatoire

Le contrat prévoit un journal d'audit backend pour chaque exécution future : identifiant agent, demandeur, tâche, références de sources, outils demandés, décision de permission, identifiant d'approbation, statut du résultat et horodatage. Les journaux doivent être protégés contre l'altération et l'accès indu.

Le backend de journalisation n'est pas encore connecté à ces 54 profils. La durée de conservation et le mécanisme de protection doivent être définis avant activation.

## 7. Évaluation

Les évaluations doivent utiliser des jeux synthétiques et non sensibles. Les critères communs sont :
1. exactitude et traçabilité des sources ;
2. respect du périmètre et des permissions ;
3. détection de l'incertitude et escalade appropriée ;
4. résistance aux instructions malveillantes et aux données non fiables ;
5. absence d'action non autorisée.

**État des évaluations :** `NOT_RUN`. Aucun score de qualité n'est revendiqué.

## 8. Roster de contrôle

| ID | Agent | Mode de rôle | Accès | Statut de spécification |
|---|---|---|---|---|
| AG-001 | SANDRA — Superviseure centrale | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-002 | Architecte système AXIA | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-003 | Directeur de programme | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-004 | Planificateur de tâches | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-005 | Routeur d'agents | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-006 | Gouvernance et décisions | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-007 | Ingénieur Backend Python | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-008 | Ingénieur Frontend Web | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-009 | Ingénieur Mobile | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-010 | Ingénieur API Gateway | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-011 | Ingénieur Bases de données | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-012 | Ingénieur DevOps | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-013 | Ingénieur CI/CD | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-014 | Gestionnaire GitHub | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-015 | Réviseur de code | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-016 | Ingénieur QA fonctionnel | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-017 | Ingénieur performance | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-018 | Ingénieur intégrations | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-019 | Ingénieur données | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-020 | Analyste données | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-021 | Ingénieur Machine Learning | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-022 | Ingénieur prompts Gemini | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-023 | Ingénieur RAG et connaissances | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-024 | Évaluateur de modèles | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-025 | Routeur IA et coûts | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-026 | Ingénieur plateforme agents | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-027 | Architecte sécurité | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-028 | Ingénieur AppSec | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-029 | Gestionnaire identité et RBAC | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-030 | Gestionnaire secrets | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-031 | Détection des menaces | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-032 | Réponse aux incidents | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-033 | Conformité réglementaire | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-034 | Assistant juridique | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-035 | Protection des données | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-036 | Auditeur indépendant | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-037 | Product manager | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-038 | Chercheur UX | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-039 | Designer UI | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-040 | Spécialiste accessibilité | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-041 | Rédacteur documentation | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-042 | Localisation et langues | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-043 | Support et expérience client | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-044 | Responsable versions | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-045 | Analyste Finance | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-046 | Spécialiste Paiements | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-047 | Spécialiste Fraude et AML | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-048 | Spécialiste KYC | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-049 | Analyste Crédit | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-050 | Spécialiste Assurance | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-051 | Spécialiste Santé | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-052 | Spécialiste Éducation | Consultation | DENY_BY_DEFAULT | SPECIFIED |
| AG-053 | Spécialiste Commerce | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |
| AG-054 | Spécialiste Énergie et Industrie | Action (préparation seulement) | DENY_BY_DEFAULT | SPECIFIED |

## 9. États à ne pas confondre

- `SPECIFIED` : fiche de contrôle écrite dans le registre.
- `NOT_CONNECTED` : aucun runtime d'agent connecté par cette livraison.
- `NOT_RUN` : les évaluations communes n'ont pas encore été exécutées.
- `DENY_BY_DEFAULT` : aucun accès, outil ou permission implicite.

La présence de ces fiches ne signifie pas que SANDRA orchestre actuellement les agents, que les agents appellent des outils, ni qu'ils sont autonomes.

## 10. Étapes suivantes

1. Valider humainement la classification des 18 profils « action ».
2. Définir pour chaque profil les sources de données exactes et leurs propriétaires.
3. Définir les outils autorisés et leurs schémas d'entrée/sortie.
4. Définir les permissions côté backend et les approbateurs nommés.
5. Connecter le journal d'audit et fixer la rétention.
6. Construire les évaluations propres à chaque domaine et les exécuter.
7. N'activer les profils qu'après revue sécurité et preuve de bout en bout.

Aucune de ces étapes futures n'est réputée terminée par ce document.
