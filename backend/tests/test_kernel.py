from app.core.kernel import KimiaKernel
from app.core.agents import AgentDescriptor
import pytest

@pytest.mark.asyncio
async def test_kernel_lifecycle_and_builtin_agents():
    kernel = KimiaKernel.build()
    assert kernel.started is False
    assert {agent.name for agent in kernel.agents.list()} == {"system.health", "system.registry"}
    await kernel.start()
    assert kernel.started is True
    await kernel.stop()
    assert kernel.started is False

def test_agent_registry_rejects_duplicate_names():
    kernel = KimiaKernel.build()
    with pytest.raises(ValueError):
        kernel.agents.register(AgentDescriptor("system.health", "duplicate"))
