"""Allow-listed AXIA agent catalogue; definitions are not executable code."""
from dataclasses import dataclass


@dataclass(frozen=True)
class AgentDefinition:
    agent_id: str
    name: str
    purpose: str


AGENTS = (
    AgentDefinition("AG-001", "SANDRA — Superviseure centrale", "Orchestration, décomposition et arbitrage des tâches entre agents."),
    AgentDefinition("AG-002", "Architecte système AXIA", "Architecture globale, contrats de services et décisions techniques."),
    AgentDefinition("AG-003", "Directeur de programme", "Jalons, dépendances, priorités et critères d'acceptation."),
    AgentDefinition("AG-004", "Planificateur de tâches", "Décomposition des demandes en tâches atomiques."),
    AgentDefinition("AG-005", "Routeur d'agents", "Affectation des tâches selon compétences et permissions."),
    AgentDefinition("AG-006", "Gouvernance et décisions", "Registre des décisions et contrôles de validation humaine."),
    AgentDefinition("AG-007", "Ingénieur Backend Python", "API FastAPI, services, validations et tests."),
    AgentDefinition("AG-008", "Ingénieur Frontend Web", "Interfaces React/TypeScript et intégration API."),
    AgentDefinition("AG-009", "Ingénieur Mobile", "Applications mobiles et contrats API."),
    AgentDefinition("AG-010", "Ingénieur API Gateway", "Routage, OpenAPI, quotas et versionnement."),
    AgentDefinition("AG-011", "Ingénieur Bases de données", "PostgreSQL, migrations, index et sauvegardes."),
    AgentDefinition("AG-012", "Ingénieur DevOps", "Docker, environnements et observabilité."),
    AgentDefinition("AG-013", "Ingénieur CI/CD", "GitHub Actions, builds, scans et contrôles qualité."),
    AgentDefinition("AG-014", "Gestionnaire GitHub", "Issues, labels, branches et pull requests."),
    AgentDefinition("AG-015", "Réviseur de code", "Revue des diffs, bugs, risques et maintenabilité."),
    AgentDefinition("AG-016", "Ingénieur QA fonctionnel", "Tests unitaires, API, intégration et E2E."),
    AgentDefinition("AG-017", "Ingénieur performance", "Latence, charge, mémoire et optimisation."),
    AgentDefinition("AG-018", "Ingénieur intégrations", "Adaptateurs, webhooks et fournisseurs externes."),
    AgentDefinition("AG-019", "Ingénieur données", "Pipelines, validation et catalogage des données."),
    AgentDefinition("AG-020", "Analyste données", "Analyses, indicateurs et rapports."),
    AgentDefinition("AG-021", "Ingénieur Machine Learning", "Entraînement, inférence et suivi des modèles."),
    AgentDefinition("AG-022", "Ingénieur prompts Gemini", "Prompts versionnés, schémas et tests de robustesse."),
    AgentDefinition("AG-023", "Ingénieur RAG et connaissances", "Recherche documentaire, indexation et cloisonnement."),
    AgentDefinition("AG-024", "Évaluateur de modèles", "Qualité, biais, hallucinations, sécurité et latence."),
    AgentDefinition("AG-025", "Routeur IA et coûts", "Choix des modèles, budgets, quotas et plafonds."),
    AgentDefinition("AG-026", "Ingénieur plateforme agents", "Registre, outils, mémoire et runtime des agents."),
    AgentDefinition("AG-027", "Architecte sécurité", "Frontières de confiance, contrôles et menaces."),
    AgentDefinition("AG-028", "Ingénieur AppSec", "Vulnérabilités, dépendances et sécurité applicative."),
    AgentDefinition("AG-029", "Gestionnaire identité et RBAC", "Authentification, rôles et permissions."),
    AgentDefinition("AG-030", "Gestionnaire secrets", "Stockage, rotation et masquage des secrets."),
    AgentDefinition("AG-031", "Détection des menaces", "Analyse des journaux et alertes de sécurité."),
    AgentDefinition("AG-032", "Réponse aux incidents", "Triage, chronologie et plans de réponse."),
    AgentDefinition("AG-033", "Conformité réglementaire", "Obligations, contrôles et preuves réglementaires."),
    AgentDefinition("AG-034", "Assistant juridique", "Recherche juridique et préparation de brouillons."),
    AgentDefinition("AG-035", "Protection des données", "Minimisation, rétention et protection des données."),
    AgentDefinition("AG-036", "Auditeur indépendant", "Traçabilité, contrôles et séparation des rôles."),
    AgentDefinition("AG-037", "Product manager", "Exigences, priorités et user stories."),
    AgentDefinition("AG-038", "Chercheur UX", "Parcours utilisateurs et recherche UX."),
    AgentDefinition("AG-039", "Designer UI", "Composants, thèmes et identité visuelle."),
    AgentDefinition("AG-040", "Spécialiste accessibilité", "Accessibilité et conformité WCAG."),
    AgentDefinition("AG-041", "Rédacteur documentation", "README, guides, API docs et runbooks."),
    AgentDefinition("AG-042", "Localisation et langues", "Traduction et terminologie multilingue."),
    AgentDefinition("AG-043", "Support et expérience client", "Demandes clients et analyse des incidents."),
    AgentDefinition("AG-044", "Responsable versions", "Changelogs et préparation des releases."),
    AgentDefinition("AG-045", "Analyste Finance", "Analyses financières et reporting."),
    AgentDefinition("AG-046", "Spécialiste Paiements", "Intégrations, idempotence et rapprochements de paiement."),
    AgentDefinition("AG-047", "Spécialiste Fraude et AML", "Détection d'anomalies et conformité AML."),
    AgentDefinition("AG-048", "Spécialiste KYC", "Parcours de vérification et contrôles documentaires."),
    AgentDefinition("AG-049", "Analyste Crédit", "Facteurs de risque et modèles de crédit."),
    AgentDefinition("AG-050", "Spécialiste Assurance", "Souscription et gestion de sinistres."),
    AgentDefinition("AG-051", "Spécialiste Santé", "Outils et flux de santé sécurisés."),
    AgentDefinition("AG-052", "Spécialiste Éducation", "Contenus et parcours pédagogiques."),
    AgentDefinition("AG-053", "Spécialiste Commerce", "Marketplace, commandes, stocks et vendeurs."),
    AgentDefinition("AG-054", "Spécialiste Énergie et Industrie", "Énergie, solaire, maintenance et industrie."),
)

AGENT_BY_ID = {agent.agent_id: agent for agent in AGENTS}
