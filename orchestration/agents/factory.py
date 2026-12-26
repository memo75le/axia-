"""Deterministic agent profile generation from validated five-level taxonomy paths."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Any

LEVELS = ("Domaine", "Métier", "Poste", "Emploi", "Compétence")
TOOLS = (
    "rechercher_domaine", "rechercher_metier", "proposer_poste",
    "proposer_emploi", "extraire_competences", "valider_chemin",
    "ajouter_noeud_propose", "journaliser_decision",
)


@dataclass(frozen=True)
class TaxonomyNode:
    node_id: str
    level: str
    parent_id: str | None
    label: str
    source: str
    code_externe: str
    source_version: str
    source_uri: str
    confidence: float
    status: str
    validated_by: str | None = None
    language: str = "und"
    country_scope: str = "global"
    synonyms: tuple[str, ...] = ()


class InsufficientTaxonomyCoverage(ValueError):
    pass


def stable_agent_id(path: list[TaxonomyNode]) -> str:
    material = "|".join(
        f"{n.source}:{n.source_version}:{n.code_externe}:{n.node_id}" for n in path
    )
    return "AXIA-AG-" + hashlib.sha256(material.encode("utf-8")).hexdigest()[:20].upper()


def build_agent_profile(path: list[TaxonomyNode]) -> dict[str, Any]:
    if tuple(node.level for node in path) != LEVELS:
        raise ValueError("path must contain Domaine > Métier > Poste > Emploi > Compétence")
    for parent, child in zip(path, path[1:]):
        if child.parent_id != parent.node_id:
            raise ValueError("taxonomy parent_id chain does not match the supplied path")
    if any(not n.source or not n.code_externe or not n.source_version or not n.source_uri for n in path):
        raise ValueError("every node must retain source, external code, version and source URI")
    if any(n.status != "valide" or not n.validated_by for n in path):
        raise ValueError("only human-validated taxonomy paths can generate active agent profiles")
    if any(not 0 <= n.confidence <= 1 for n in path):
        raise ValueError("confidence must be between 0 and 1")
    return {
        "agent_id": stable_agent_id(path),
        "taxonomy_path": [{
            "node_id":n.node_id,"level":n.level,"label":n.label,
            "source":n.source,"code_externe":n.code_externe,
            "source_version":n.source_version,"source_uri":n.source_uri,
            "confidence":n.confidence,"validated_by":n.validated_by,
            "language":n.language,"country_scope":n.country_scope,
            "synonyms":list(n.synonyms)
        } for n in path],
        "scope": {
            "source_ids":sorted({n.source for n in path}),
            "external_codes":[n.code_externe for n in path]
        },
        "system_prompt_template":"AXIA_TAXONOMY_SPECIALIST_V1",
        "allowed_tools":list(TOOLS),
        "denied_tools":["shell","payments","deploy","secrets","unrestricted_write"],
        "model_policy":"route_by_evaluation_and_capability; never assume every catalogue model is downloadable",
        "status":"sleep",
        "human_escalation":True
    }


def generate_profiles(paths: list[list[TaxonomyNode]], target_count: int = 3413) -> list[dict[str, Any]]:
    """Generate no more than target_count profiles; never fabricate missing taxonomy paths."""
    if target_count < 1:
        raise ValueError("target_count must be positive")
    profiles: dict[str, dict[str, Any]] = {}
    for path in paths:
        profile = build_agent_profile(path)
        profiles[profile["agent_id"]] = profile
    ordered = [profiles[key] for key in sorted(profiles)]
    if len(ordered) < target_count:
        raise InsufficientTaxonomyCoverage(
            f"only {len(ordered)} unique validated paths available; {target_count} required"
        )
    return ordered[:target_count]
