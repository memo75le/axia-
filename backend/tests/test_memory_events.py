import pytest
from app.core.memory import WorkingMemory
from app.core.events import EventBus


def test_working_memory_is_bounded_and_copies_items():
    memory = WorkingMemory(capacity=2)
    source = {"value": 1}
    memory.remember(source)
    source["value"] = 9
    memory.remember({"value": 2})
    memory.remember({"value": 3})
    assert memory.recent() == [{"value": 2}, {"value": 3}]

@pytest.mark.asyncio
async def test_event_bus_dispatches_subscribers():
    bus = EventBus()
    seen = []
    bus.subscribe("demo", lambda event: seen.append(event.payload["ok"]))
    await bus.publish(bus.create("demo", "test", {"ok": True}))
    assert seen == [True]
