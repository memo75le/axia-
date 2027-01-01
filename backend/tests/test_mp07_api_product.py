import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_PRODUCT = {
    "product_id": "catalogue-api",
    "name": "Catalogue API",
    "version": "1.0.0",
    "base_path": "/api/v1/catalogue",
    "authentication": "required",
    "scopes": ["catalogue:read"],
}


def test_api_product_preview_accepts_internal_declarative_contract():
    component, normalized = preview_domain_payload("MP07", VALID_PRODUCT)

    assert component == "ApiProduct"
    assert normalized["base_path"] == "/api/v1/catalogue"
    assert normalized["scopes"] == ["catalogue:read"]


@pytest.mark.parametrize(
    "changes",
    [
        {"version": "v1"},
        {"version": "1.0"},
        {"base_path": "https://example.org/api"},
        {"base_path": "/api/../../outside"},
        {"authentication": "optional"},
    ],
)
def test_api_product_preview_rejects_invalid_declarations(changes):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP07", {**VALID_PRODUCT, **changes})


def test_api_product_preview_rejects_more_than_schema_scope_limit():
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP07",
            {**VALID_PRODUCT, "scopes": [f"scope:{index}" for index in range(41)]},
        )
