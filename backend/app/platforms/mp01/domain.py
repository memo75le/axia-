from pydantic import Field

from ..base import DomainModel


class WalletAccountPreview(DomainModel):
    account_id: str = Field(min_length=3, max_length=80)
    owner_id: str = Field(min_length=3, max_length=80)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    opening_balance_units: int = Field(default=0, ge=0)
