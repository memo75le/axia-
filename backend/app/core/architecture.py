"""Architecture inventory and deployment boundaries for AXIA."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class ArchitectureComponent:
    domain: str
    component: str
    status: str
    evidence: str
    production_ready: bool = False


ARCHITECTURE_COMPONENTS: tuple[ArchitectureComponent, ...] = (
    ArchitectureComponent("style", "modular-monolith", "baseline", "FastAPI service with isolated platform domain modules", True),
    ArchitectureComponent("style", "targeted-microservices", "planned", "No independently deployed services"),
    ArchitectureComponent("style", "event-driven", "baseline", "In-process EventBus and PostgreSQL runtime event journal"),
    ArchitectureComponent("style", "api-first", "baseline", "FastAPI OpenAPI and typed Pydantic contracts"),
    ArchitectureComponent("style", "domain-driven-design", "baseline", "MP bounded contracts and platform modules"),
    ArchitectureComponent("style", "multi-tenant", "partial", "Organization roles and database membership; RLS not implemented"),
    ArchitectureComponent("style", "cell-based", "planned", "No cell isolation or regional deployment"),
    ArchitectureComponent("edge", "api-gateway-waf-cdn", "planned", "No production edge proxy is configured"),
    ArchitectureComponent("frontend", "catalogue-html-css-js", "implemented", "Public catalogue and platform shell are served by FastAPI"),
    ArchitectureComponent("frontend", "react-next-angular-vue", "planned", "Framework choice remains to be made"),
    ArchitectureComponent("frontend", "design-system", "planned", "No versioned component package"),
    ArchitectureComponent("frontend", "pwa-mobile", "planned", "No service worker or installable shell"),
    ArchitectureComponent("mobile", "native-or-cross-platform", "planned", "No iOS or Android application"),
    ArchitectureComponent("backend", "rest-openapi", "implemented", "FastAPI routes expose OpenAPI"),
    ArchitectureComponent("backend", "graphql", "planned", "No GraphQL schema"),
    ArchitectureComponent("backend", "grpc", "planned", "No gRPC services"),
    ArchitectureComponent("backend", "websocket-sse", "planned", "No realtime transport"),
    ArchitectureComponent("backend", "event-bus", "partial", "In-process only; Kafka/NATS/RabbitMQ not deployed"),
    ArchitectureComponent("backend", "outbox-pattern", "planned", "No transactional outbox"),
    ArchitectureComponent("backend", "idempotency", "baseline", "Wallet sandbox transfer idempotency"),
    ArchitectureComponent("data", "postgresql", "implemented", "OLTP migrations and seed data"),
    ArchitectureComponent("data", "cache", "planned", "No distributed cache"),
    ArchitectureComponent("data", "search", "planned", "No search engine"),
    ArchitectureComponent("data", "object-storage", "planned", "No object storage"),
    ArchitectureComponent("data", "lakehouse-warehouse", "planned", "No analytics platform"),
    ArchitectureComponent("identity", "oidc-oauth", "partial", "RS256 JWT verification without real OIDC provider"),
    ArchitectureComponent("identity", "rbac", "implemented", "Roles and permission checks"),
    ArchitectureComponent("identity", "abac-policy-engine", "planned", "No OPA/Cedar integration"),
    ArchitectureComponent("identity", "mfa-sso-scim", "planned", "No provider integration"),
    ArchitectureComponent("identity", "vault-secrets", "planned", "No secrets manager"),
    ArchitectureComponent("infrastructure", "docker-compose", "implemented", "Local PostgreSQL and API"),
    ArchitectureComponent("infrastructure", "kubernetes", "planned", "No cluster manifests or deployment"),
    ArchitectureComponent("infrastructure", "iac-gitops", "baseline", "Docker and SQL are versioned; Terraform/ArgoCD not deployed"),
    ArchitectureComponent("infrastructure", "ci-cd", "baseline", "GitHub Actions structure/backend/polyglot checks"),
    ArchitectureComponent("observability", "health", "implemented", "Liveness and readiness endpoints"),
    ArchitectureComponent("observability", "logs-metrics-traces", "planned", "No central Prometheus/OpenTelemetry pipeline"),
    ArchitectureComponent("observability", "slo-alerting", "planned", "No SLO or on-call integration"),
    ArchitectureComponent("security", "rbac-jwt-audit", "baseline", "Authentication, permissions and audit routes"),
    ArchitectureComponent("security", "secret-scanning", "baseline", "Repository CI patterns; no external secret manager"),
    ArchitectureComponent("security", "sast-dast-sca", "planned", "No complete security toolchain"),
    ArchitectureComponent("security", "compliance", "planned", "GDPR/ISO/SOC/HIPAA/PCI controls not certified"),
    ArchitectureComponent("resilience", "backup-restore", "baseline", "Versioned scripts exist"),
    ArchitectureComponent("resilience", "multi-az-multi-region", "planned", "No regional deployment"),
    ArchitectureComponent("resilience", "chaos-canary-dr", "planned", "No resilience control plane"),
    ArchitectureComponent("quality", "unit-api-tests", "implemented", "Pytest backend suite"),
    ArchitectureComponent("quality", "e2e-performance-chaos", "planned", "No complete browser/performance/chaos suite"),
    ArchitectureComponent("idp", "developer-catalog", "partial", "AXIA Lab component registry"),
    ArchitectureComponent("idp", "golden-path-toolchain-registry", "partial", "Toolchain registry and smoke workflow"),
    ArchitectureComponent("finops", "tagging-budgets-optimization", "planned", "No cloud billing or quota integration"),
)


def architecture_inventory() -> list[dict[str, object]]:
    return [asdict(component) for component in ARCHITECTURE_COMPONENTS]


def architecture_summary() -> dict[str, object]:
    inventory = architecture_inventory()
    counts = {
        status: sum(item["status"] == status for item in inventory)
        for status in ("implemented", "baseline", "partial", "planned")
    }
    return {
        "components": inventory,
        "count": len(inventory),
        "status_counts": counts,
        "current_boundary": "development-foundation",
        "production_deployment": False,
    }
