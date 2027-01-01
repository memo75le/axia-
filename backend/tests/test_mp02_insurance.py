import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload
from app.platforms.mp02.domain import InsuranceProduct


VALID_PRODUCT = {
    "product_code": "health-basic",
    "name": "Health Basic",
    "category": "health",
    "premium_units": 500,
    "coverage_limit_units": 100_000,
    "billing_period": "monthly",
    "currency": "XAF",
}


def test_insurance_product_preview_is_normalized_without_persistence():
    component, normalized = preview_domain_payload("MP02", VALID_PRODUCT)

    assert component == "InsuranceProduct"
    assert normalized["currency"] == "XAF"
    assert normalized["coverage_limit_units"] >= normalized["premium_units"]


def test_insurance_product_rejects_unknown_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP02",
            {**VALID_PRODUCT, "policy_number": "synthetic-only"},
        )


def test_insurance_product_rejects_invalid_category_currency_and_period():
    with pytest.raises(ValidationError):
        InsuranceProduct.model_validate(
            {
                **VALID_PRODUCT,
                "category": "speculative",
                "currency": "xaf",
                "billing_period": "daily",
            }
        )
