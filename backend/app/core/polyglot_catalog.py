"""Authoritative polyglot engineering catalog for AXIA."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class PolyglotLanguage:
    language: str
    domain: str
    usage: str
    implementation_status: str


LANGUAGE_CATALOG: tuple[PolyglotLanguage, ...] = (
    PolyglotLanguage("Java", "Backend / API", "Services, API et métier transactionnel", "baseline"),
    PolyglotLanguage("Kotlin", "Backend / API", "Services, API et applications Android", "baseline"),
    PolyglotLanguage("Scala", "Backend / API", "Services distribués et traitement data", "planned"),
    PolyglotLanguage("Python", "Backend / API", "API FastAPI, validation, métier et IA", "implemented"),
    PolyglotLanguage("Go", "Backend / API", "Services rapides, API et outils CLI", "implemented"),
    PolyglotLanguage("Rust", "Backend / API", "Performance, sécurité mémoire et services système", "planned"),
    PolyglotLanguage("C#", "Backend / API", "Services Microsoft et intégrations entreprise", "baseline"),
    PolyglotLanguage("F#", "Backend / API", "Calcul métier typé et composants fonctionnels", "planned"),
    PolyglotLanguage("PHP", "Backend / API", "Adaptateurs web et intégrations applicatives", "baseline"),
    PolyglotLanguage("Ruby", "Backend / API", "Automatisation, intégrations et outils", "baseline"),
    PolyglotLanguage("Perl", "Backend / API", "Scripts d'intégration et migration", "planned"),
    PolyglotLanguage("TypeScript/Node.js", "Backend / API", "API, outils et interfaces temps réel", "implemented"),
    PolyglotLanguage("Elixir", "Backend / API", "Services concurrents et événements temps réel", "planned"),
    PolyglotLanguage("Erlang", "Backend / API", "Télécommunications et systèmes tolérants aux pannes", "planned"),
    PolyglotLanguage("Clojure", "Backend / API", "Services fonctionnels JVM", "planned"),
    PolyglotLanguage("Haskell", "Backend / API", "Modèles métier fortement typés", "planned"),
    PolyglotLanguage("C", "Backend / API", "Composants natifs et interfaces système", "baseline"),
    PolyglotLanguage("C++", "Backend / API", "Performance, simulation et composants natifs", "baseline"),
    PolyglotLanguage("D", "Backend / API", "Outils natifs à forte performance", "planned"),
    PolyglotLanguage("Nim", "Backend / API", "Petits outils natifs rapides", "planned"),
    PolyglotLanguage("Zig", "Backend / API", "Infrastructure native et interopérabilité", "planned"),
    PolyglotLanguage("HTML", "Frontend web", "Structure sémantique des interfaces", "implemented"),
    PolyglotLanguage("CSS", "Frontend web", "Design system et mise en page", "implemented"),
    PolyglotLanguage("JavaScript", "Frontend web", "Interactions web et intégration API", "implemented"),
    PolyglotLanguage("WebAssembly", "Frontend web", "Calcul web haute performance", "planned"),
    PolyglotLanguage("Swift", "Mobile", "Applications iOS natives", "planned"),
    PolyglotLanguage("Objective-C", "Mobile", "Compatibilité et maintenance iOS", "legacy"),
    PolyglotLanguage("Kotlin", "Mobile", "Applications Android natives", "baseline"),
    PolyglotLanguage("Java", "Mobile", "Applications Android historiques", "baseline"),
    PolyglotLanguage("Dart", "Mobile", "Applications multiplateformes Flutter", "baseline"),
    PolyglotLanguage("C#", "Mobile", "Applications Xamarin/MAUI multiplateformes", "baseline"),
    PolyglotLanguage("TypeScript", "Mobile", "Applications multiplateformes TypeScript", "baseline"),
    PolyglotLanguage("R", "Data / IA", "Analyse statistique et recherche", "planned"),
    PolyglotLanguage("SQL", "Data / IA", "Modèle relationnel, migrations et intégrité", "implemented"),
    PolyglotLanguage("Julia", "Data / IA", "Calcul scientifique et numérique", "planned"),
    PolyglotLanguage("MATLAB", "Data / IA", "Calcul scientifique propriétaire", "planned"),
    PolyglotLanguage("SAS", "Data / IA", "Analyse statistique institutionnelle", "planned"),
    PolyglotLanguage("Stata", "Data / IA", "Études et statistiques économiques", "planned"),
    PolyglotLanguage("CUDA", "Data / IA", "Accélération GPU NVIDIA", "planned"),
    PolyglotLanguage("OpenCL", "Data / IA", "Calcul parallèle sur accélérateurs", "planned"),
    PolyglotLanguage("Bash", "Infra / DevOps", "Automatisation locale et sauvegardes", "implemented"),
    PolyglotLanguage("PowerShell", "Infra / DevOps", "Automatisation Windows", "baseline"),
    PolyglotLanguage("HCL", "Infra / DevOps", "Terraform et infrastructure déclarative", "baseline"),
    PolyglotLanguage("YAML", "Infra / DevOps", "Kubernetes, CI/CD et configuration", "implemented"),
    PolyglotLanguage("JSON", "Infra / DevOps", "Contrats, configuration et données", "implemented"),
    PolyglotLanguage("TOML", "Infra / DevOps", "Configuration des outils", "implemented"),
    PolyglotLanguage("Groovy", "Infra / DevOps", "Pipelines Jenkins et automatisation JVM", "planned"),
    PolyglotLanguage("Lua", "Infra / DevOps", "Plugins et automatisation légère", "planned"),
    PolyglotLanguage("Gherkin", "Tests", "Scénarios BDD lisibles", "baseline"),
    PolyglotLanguage("Python", "Sécurité", "Audit, scan et automatisation de sécurité", "implemented"),
    PolyglotLanguage("Go", "Sécurité", "Agents et scanners de sécurité natifs", "baseline"),
    PolyglotLanguage("Bash", "Sécurité", "Automatisation de contrôle et audit système", "implemented"),
    PolyglotLanguage("Rust", "Sécurité", "Outils mémoire-sûrs et robustes", "planned"),
    PolyglotLanguage("SQL", "Sécurité", "Audit des données et détection d'anomalies", "implemented"),
    PolyglotLanguage("Solidity", "Blockchain", "Contrats intelligents Ethereum", "not-approved"),
    PolyglotLanguage("MicroPython", "IoT / embarqué", "Prototypes de capteurs et appareils", "planned"),
    PolyglotLanguage("Assembleur", "IoT / embarqué", "Contrôle matériel critique", "planned"),
    PolyglotLanguage("COBOL", "Legacy / migration", "Reprise de systèmes financiers", "legacy"),
    PolyglotLanguage("Fortran", "Legacy / migration", "Calcul scientifique historique", "legacy"),
    PolyglotLanguage("Pascal", "Legacy / migration", "Migration d'applications historiques", "legacy"),
    PolyglotLanguage("Delphi", "Legacy / migration", "Applications Windows historiques", "legacy"),
    PolyglotLanguage("VB.NET", "Legacy / migration", "Migration d'applications .NET historiques", "legacy"),
    PolyglotLanguage("VBA", "Legacy / migration", "Automatisation Office contrôlée", "legacy"),
    PolyglotLanguage("Ada", "Legacy / migration", "Systèmes critiques historiques", "legacy"),
    PolyglotLanguage("RPG", "Legacy / migration", "Applications IBM i historiques", "legacy"),
    PolyglotLanguage("Dockerfile", "DSL / config", "Construction d'images reproductibles", "implemented"),
    PolyglotLanguage("Makefile", "DSL / config", "Automatisation locale des commandes", "baseline"),
    PolyglotLanguage("Terraform HCL", "DSL / config", "Provisionnement cloud déclaratif", "baseline"),
    PolyglotLanguage("Kubernetes YAML", "DSL / config", "Déploiement d'applications cloud natives", "baseline"),
    PolyglotLanguage("GraphQL", "DSL / config", "Contrats de données graphiques", "planned"),
)


def list_polyglot_languages() -> list[dict[str, str]]:
    return [asdict(item) for item in LANGUAGE_CATALOG]
