"""OS KIMIA application kernel: deterministic startup and component registry."""
from dataclasses import dataclass
from .agents import AgentDescriptor, AgentRegistry
from .events import EventBus
from .memory import WorkingMemory
from .sandra import SandraSupervisor

@dataclass
class KimiaKernel:
    agents: AgentRegistry
    events: EventBus
    memory: WorkingMemory
    sandra: SandraSupervisor
    started: bool = False

    @classmethod
    def build(cls) -> "KimiaKernel":
        registry = AgentRegistry()
        registry.register(AgentDescriptor("system.health", "Reports runtime health"))
        registry.register(AgentDescriptor("system.registry", "Exposes the canonical platform registry"))
        return cls(registry, EventBus(), WorkingMemory(), SandraSupervisor())

    async def start(self) -> None:
        if self.started:
            return
        self.started = True
        await self.events.publish(self.events.create("kernel.started", "kimia.kernel", {"agents": len(self.agents.list())}))

    async def stop(self) -> None:
        self.started = False
