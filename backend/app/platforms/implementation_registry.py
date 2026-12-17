"""Concrete implementation inventory for the twenty canonical platforms."""

from dataclasses import asdict, dataclass

from .domain_registry import DOMAIN_MODELS


@dataclass(frozen=True)
class PlatformImplementation:
    code: str
    name: str
    domain_component: str
    sandbox_operations: tuple[str, ...]
    real_world_operations_enabled: bool
    implementation_status: str


NAMES = {
    "MP01": "Finance",
    "MP02": "Assurance",
    "MP03": "Santé",
    "MP04": "Science",
    "MP05": "Éducation",
    "MP06": "Territoire",
    "MP07": "Tech",
    "MP08": "Intelligence",
    "MP09": "Connect",
    "MP10": "Industrie",
    "MP11": "Énergie",
    "MP12": "Défense",
    "MP13": "Planète",
    "MP14": "Mobilité",
    "MP15": "Média",
    "MP16": "Commerce",
    "MP17": "État",
    "MP18": "Social",
    "MP19": "Loisirs",
    "MP20": "Exploration",
}

COMMON_SANDBOX_OPERATIONS = (
    "domain.preview",
    "sandbox.create",
    "sandbox.list",
    "sandbox.get",
    "sandbox.delete",
)


def list_platform_implementations() -> list[dict[str, object]]:
    implementations = []
    for code, model in DOMAIN_MODELS.items():
        implementations.append(
            asdict(
                PlatformImplementation(
                    code=code,
                    name=NAMES[code],
                    domain_component=model.__name__,
                    sandbox_operations=COMMON_SANDBOX_OPERATIONS,
                    real_world_operations_enabled=False,
                    implementation_status="sandbox-only",
                )
            )
        )
    return implementations


def get_platform_implementation(code: str) -> dict[str, object] | None:
    normalized = code.upper()
    if normalized not in DOMAIN_MODELS:
        return None
    return next(
        item
        for item in list_platform_implementations()
        if item["code"] == normalized
    )
