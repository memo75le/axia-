"""Shared engineering baseline for every canonical AXIA platform."""

from dataclasses import asdict, dataclass
from .polyglot_catalog import list_polyglot_languages


@dataclass(frozen=True)
class PlatformEngineeringProfile:
    code: str
    primary_languages: tuple[str, ...]
    supporting_languages: tuple[str, ...]
    architecture: tuple[str, ...]
    delivery_practices: tuple[str, ...]
    quality_gates: tuple[str, ...]
    operational_controls: tuple[str, ...]
    implementation_status: str
    polyglot_languages: tuple[dict[str, str], ...]


COMMON_ARCHITECTURE = (
    "api-first",
    "domain-driven design",
    "modular monolith where it reduces cross-domain coupling",
    "event-driven integration for asynchronous boundaries",
)
COMMON_DELIVERY = (
    "trunk-based development",
    "small pull requests",
    "code review",
    "TDD / BDD / ATDD",
    "CI/CD",
    "feature flags",
)
COMMON_QUALITY = (
    "typed contracts",
    "unit and integration tests",
    "API contract tests",
    "security scanning",
    "dependency review",
    "observable health checks",
)
COMMON_OPERATIONAL = (
    "structured logs",
    "metrics",
    "distributed traces",
    "SLO and incident review",
    "least-privilege access",
    "no real-world side effects without integration approval",
)


DOMAIN_LANGUAGES: dict[str, tuple[str, str]] = {
    "MP01": ("Python", "Go"),
    "MP02": ("Python", "Java"),
    "MP03": ("Python", "Java"),
    "MP04": ("Python", "Julia"),
    "MP05": ("TypeScript", "Python"),
    "MP06": ("Python", "Go"),
    "MP07": ("Go", "TypeScript"),
    "MP08": ("Python", "Go"),
    "MP09": ("TypeScript", "Go"),
    "MP10": ("Rust", "C++"),
    "MP11": ("Python", "Rust"),
    "MP12": ("Rust", "Python"),
    "MP13": ("Python", "Go"),
    "MP14": ("Go", "Kotlin"),
    "MP15": ("TypeScript", "Python"),
    "MP16": ("TypeScript", "Python"),
    "MP17": ("Java", "TypeScript"),
    "MP18": ("TypeScript", "Go"),
    "MP19": ("TypeScript", "Python"),
    "MP20": ("Python", "Rust"),
}


def build_platform_engineering_profile(code: str) -> dict[str, object]:
    if code not in DOMAIN_LANGUAGES:
        raise KeyError(code)
    primary, secondary = DOMAIN_LANGUAGES[code]
    profile = PlatformEngineeringProfile(
        code=code,
        primary_languages=(primary, "TypeScript", "HTML", "CSS"),
        supporting_languages=(secondary, "SQL", "Go", "Bash", "YAML"),
        architecture=COMMON_ARCHITECTURE,
        delivery_practices=COMMON_DELIVERY,
        quality_gates=COMMON_QUALITY,
        operational_controls=COMMON_OPERATIONAL,
        implementation_status="engineering-baseline",
        polyglot_languages=tuple(list_polyglot_languages()),
    )
    return asdict(profile)
