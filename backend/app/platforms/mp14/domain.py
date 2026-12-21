from pydantic import Field

from ..base import DomainModel
from .delivery import Delivery, DeliveryTracker

class DeliveryRequest(DomainModel):
    sender_id: str = Field(min_length=3, max_length=80)
    recipient_id: str = Field(min_length=3, max_length=80)
    actor_id: str = Field(min_length=3, max_length=80)

    def create_in(self, tracker: DeliveryTracker) -> Delivery:
        return tracker.create(
            sender_id=self.sender_id,
            recipient_id=self.recipient_id,
            actor_id=self.actor_id,
        )
