"""Typed, non-persistent domain previews for the twenty AXIA platforms."""
from .base import DomainModel
from .mp01.domain import WalletAccountPreview
from .mp02.domain import InsuranceProduct
from .mp03.domain import AppointmentRequest
from .mp04.domain import ResearchDataset
from .mp05.domain import CourseDefinition
from .mp06.domain import PropertyListing
from .mp07.domain import ApiProduct
from .mp08.domain import ModelArtifact
from .mp09.domain import ConnectorDefinition
from .mp10.domain import IndustrialAsset
from .mp11.domain import SolarKit
from .mp12.domain import SafetyPolicyRecord
from .mp13.domain import CropPlan
from .mp14.domain import DeliveryRequest
from .mp15.domain import MediaArticle
from .mp16.domain import TemporaryListing
from .mp17.domain import PublicService
from .mp18.domain import Community
from .mp19.domain import LeisureEvent
from .mp20.domain import ExplorationCollection


DOMAIN_MODELS: dict[str, type[DomainModel]] = {
    "MP01": WalletAccountPreview,
    "MP02": InsuranceProduct,
    "MP03": AppointmentRequest,
    "MP04": ResearchDataset,
    "MP05": CourseDefinition,
    "MP06": PropertyListing,
    "MP07": ApiProduct,
    "MP08": ModelArtifact,
    "MP09": ConnectorDefinition,
    "MP10": IndustrialAsset,
    "MP11": SolarKit,
    "MP12": SafetyPolicyRecord,
    "MP13": CropPlan,
    "MP14": DeliveryRequest,
    "MP15": MediaArticle,
    "MP16": TemporaryListing,
    "MP17": PublicService,
    "MP18": Community,
    "MP19": LeisureEvent,
    "MP20": ExplorationCollection,
}


def preview_domain_payload(
    code: str, payload: dict[str, object]
) -> tuple[str, dict[str, object]]:
    """Validate and normalize one platform-specific payload without persisting it."""
    model = DOMAIN_MODELS[code]
    normalized = model.model_validate(payload).model_dump(mode="json")
    return model.__name__, normalized
