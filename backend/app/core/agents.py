"""Explicit, allow-listed agent registry. No dynamic code loading."""
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class AgentDescriptor:
    name: str
    purpose: str
    enabled: bool = True

class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, AgentDescriptor] = {}

    def register(self, agent: AgentDescriptor) -> None:
        if not agent.name or agent.name in self._agents:
            raise ValueError("Agent name must be unique and non-empty")
        self._agents[agent.name] = agent

    def list(self) -> list[AgentDescriptor]:
        return sorted(self._agents.values(), key=lambda item: item.name)

    def get(self, name: str) -> AgentDescriptor | None:
        return self._agents.get(name)
