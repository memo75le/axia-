"""SANDRA's initial supervisory shell; no model or autonomous actions attached."""
from dataclasses import dataclass
from .agents import AgentRegistry

@dataclass(frozen=True)
class RuntimeAssessment:
    status: str
    registered_agents: int
    note: str

class SandraSupervisor:
    def assess(self, agents: AgentRegistry) -> RuntimeAssessment:
        enabled = sum(1 for agent in agents.list() if agent.enabled)
        return RuntimeAssessment(
            status="nominal" if enabled else "degraded",
            registered_agents=enabled,
            note="Supervision locale uniquement ; aucun modèle IA externe connecté.",
        )
