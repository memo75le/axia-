"""Generate platform-scoped AI agent blueprints without starting model processes."""
from dataclasses import asdict, dataclass

from .platform_tools import PLATFORM_REFERENCES


PLATFORM_DOMAINS: dict[str, tuple[str, str]] = {
    "MP01": ("Finance", "wallet, paiements, risque et conformité financière"),
    "MP02": ("Assurance", "produits, polices et gestion des sinistres"),
    "MP03": ("Santé", "interopérabilité, consentement et sécurité clinique"),
    "MP04": ("Science", "métadonnées de recherche, provenance et reproductibilité"),
    "MP05": ("Éducation", "cours, progression, évaluation et accessibilité"),
    "MP06": ("Territoire", "données géospatiales, immobilier et sources locales"),
    "MP07": ("Tech", "API, catalogue développeur et expérience développeur"),
    "MP08": ("Intelligence", "LLM, vision, évaluation et orchestration KIMIA/SANDRA"),
    "MP09": ("Connect", "protocoles, fédération, identité et événements"),
    "MP10": ("Industrie", "interopérabilité industrielle et sûreté opérationnelle"),
    "MP11": ("Énergie", "solaire, IoT énergétique et sécurité fonctionnelle"),
    "MP12": ("Défense", "gouvernance et sécurité civile non opérationnelle"),
    "MP13": ("Planète", "agronomie, cultures, météo et données de marché"),
    "MP14": ("Mobilité", "transport, livraison et sécurité des déplacements"),
    "MP15": ("Média", "métadonnées éditoriales, provenance, droits et modération"),
    "MP16": ("Commerce", "catalogue, vendeurs, annonces et commandes"),
    "MP17": ("État", "services publics, confidentialité et intégrations autorisées"),
    "MP18": ("Social", "communautés, messagerie et modération"),
    "MP19": ("Loisirs", "événements, lieux, billetterie et accessibilité"),
    "MP20": ("Exploration", "catalogues spatio-temporels et données scientifiques ouvertes"),
}

SQUAD_ROLES = (
    ("PRODUCT", "Analyste produit", "Décomposer les besoins documentés en critères d'acceptation."),
    ("BACKEND", "Ingénieur backend/API", "Proposer les contrats, validations et services backend."),
    ("FRONTEND", "Ingénieur frontend/mobile", "Proposer les écrans et parcours frontend/mobile."),
    ("DOMAIN", "Ingénieur domaine/intégration", "Concevoir les modèles et adaptateurs du domaine."),
    ("QA", "Agent QA", "Produire des scénarios, tests et rapports de qualité."),
    ("UX", "Agent UX/accessibilité", "Analyser les parcours, langues et besoins d'accessibilité."),
    ("DOCS", "Agent documentation/revue", "Documenter les contrats et relever les écarts de statut."),
)

GROUPS = (
    "Découverte et onboarding",
    "Parcours métier principal",
    "Partenaires et réalisation du service",
    "Suivi, confiance et cycle de vie",
)

PLATFORM_ROLE_COUNTS = {
    "squad_builders": 210,
    "coordination": 45,
    "platform_engineering": 30,
    "specialists": 15,
    "total": 300,
}


@dataclass(frozen=True)
class PlatformAgentBlueprint:
    agent_id: str
    platform_code: str
    platform_name: str
    workstream: str
    role: str
    purpose: str
    status: str = "planned"
    execution_enabled: bool = False
    allowed_tools: tuple[str, ...] = ()


def _blueprint(
    code: str,
    platform_name: str,
    suffix: str,
    workstream: str,
    role: str,
    purpose: str,
) -> PlatformAgentBlueprint:
    return PlatformAgentBlueprint(
        agent_id=f"{code}-{suffix}",
        platform_code=code,
        platform_name=platform_name,
        workstream=workstream,
        role=role,
        purpose=f"{purpose} Contexte métier: {PLATFORM_DOMAINS[code][1]}.",
    )


def list_platform_agents(code: str) -> list[dict[str, object]]:
    """Return exactly 300 deterministic blueprints; no LLM is started."""
    platform_name, _ = PLATFORM_DOMAINS[code]
    agents: list[PlatformAgentBlueprint] = []

    for squad_number in range(1, 31):
        group_index = min((squad_number - 1) // 8, 3)
        workstream = GROUPS[group_index]
        for role_code, role, purpose in SQUAD_ROLES:
            agents.append(
                _blueprint(
                    code,
                    platform_name,
                    f"BUILD-S{squad_number:02d}-{role_code}",
                    f"Squad {squad_number:02d} — {workstream}",
                    role,
                    purpose,
                )
            )

    agents.append(
        _blueprint(
            code,
            platform_name,
            "COORD-PLATFORM",
            "Coordination",
            "Orchestrateur plateforme",
            "Prioriser les propositions et coordonner les dépendances sans appliquer de changements.",
        )
    )
    for group_number, group_name in enumerate(GROUPS, start=1):
        agents.append(
            _blueprint(
                code,
                platform_name,
                f"COORD-GROUP-{group_number:02d}",
                group_name,
                "Coordinateur de groupe",
                "Répartir le travail proposé entre squads et signaler les blocages.",
            )
        )
    for squad_number in range(1, 31):
        agents.append(
            _blueprint(
                code,
                platform_name,
                f"COORD-SQUAD-{squad_number:02d}",
                f"Squad {squad_number:02d}",
                "Coordinateur de squad",
                "Décomposer les tâches de squad et préparer un plan de revue humaine.",
            )
        )
    for number in range(1, 3):
        agents.append(
            _blueprint(
                code,
                platform_name,
                f"COORD-PROGRAM-{number:02d}",
                "Coordination",
                "Coordinateur programme",
                "Suivre les jalons, dépendances et risques entre groupes.",
            )
        )
    for number in range(1, 7):
        agents.append(
            _blueprint(
                code,
                platform_name,
                f"COORD-CHAPTER-{number:02d}",
                "Coordination",
                "Coordinateur de chapitre",
                "Partager les pratiques et vérifier la cohérence des propositions.",
            )
        )
    for number in range(1, 3):
        agents.append(
            _blueprint(
                code,
                platform_name,
                f"COORD-OPS-{number:02d}",
                "Coordination",
                "Agent opérations",
                "Préparer les rapports de statut et maintenir les liens de documentation.",
            )
        )

    platform_roles = (
        ("SRE", "Agent SRE", "Préparer des propositions de fiabilité et disponibilité."),
        ("DEVOPS", "Agent DevOps", "Préparer des propositions de CI/CD et d'environnements."),
        ("PLATFORM", "Agent plateforme", "Analyser les capacités de plateforme et leurs dépendances."),
        ("OBSERVABILITY", "Agent observabilité", "Définir des propositions de métriques, traces et alertes."),
        ("RELIABILITY", "Agent fiabilité", "Analyser les incidents et proposer des tests de résilience."),
    )
    for number in range(1, 31):
        role_code, role, purpose = platform_roles[(number - 1) % len(platform_roles)]
        agents.append(
            _blueprint(
                code,
                platform_name,
                f"PLATFORM-{role_code}-{number:02d}",
                "Ingénierie plateforme",
                role,
                purpose,
            )
        )

    specialists = (
        *((f"SECURITY-{number:02d}", "Spécialiste sécurité/conformité", "Relever les risques et proposer des contrôles.") for number in range(1, 7)),
        *((f"ARCHITECTURE-{number:02d}", "Architecte", "Analyser les contrats, dépendances et frontières de composants.") for number in range(1, 4)),
        *((f"DATA-AI-{number:02d}", "Spécialiste données/IA", "Proposer des schémas, évaluations et contrôles de qualité.") for number in range(1, 5)),
        *((f"RELEASE-{number:02d}", "Spécialiste release", "Préparer une revue de version et de compatibilité.") for number in range(1, 3)),
    )
    for suffix, role, purpose in specialists:
        agents.append(
            _blueprint(code, platform_name, f"SPECIALIST-{suffix}", "Chapters spécialistes", role, purpose)
        )

    if len(agents) != PLATFORM_ROLE_COUNTS["total"]:
        raise RuntimeError(f"Platform agent blueprint count for {code}: {len(agents)}")
    return [asdict(agent) for agent in agents]


def list_platform_agent_references(code: str) -> list[dict[str, str]]:
    return list(PLATFORM_REFERENCES[code])
