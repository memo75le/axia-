#!/usr/bin/env python3
"""Complète le manifeste de complétion de chacune des 20 plateformes AXIA.

Lit les sources déjà présentes dans le dépôt et écrit `platforms/MPxx/PLATFORM_COMPLETION.yaml` :

- nom canonique : depuis `platforms/MPxx/README.md` ou `docs/PLATFORM-SPECIFICATIONS.md` ;
- périmètre et classification des données : depuis `docs/PLATFORM-SPECIFICATIONS.md` ;
- état réel : paragraphe « État réel » de `platforms/MPxx/README.md` (Prototype sandbox / contrat
  validable / squelette) ;
- contrat de domaine : classe Pydantic dans `backend/app/platforms/mpXX/domain.py` ;
- service sandbox : `PlatformSandboxService` de `backend/app/platforms/sandbox_services.py` ;
- aucun secret, aucune donnée inventée : les champs inconnus restent `null` ou `[À FOURNIR]`.

Le script est idempotent et n'écrit que les manifestes `PLATFORM_COMPLETION.yaml`.
Usage : python3 scripts/platforms/complete_platforms.py [--root .] [--dry-run]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TRANVERSAL = "[AXIA-ID, AXIA-GATEWAY, AXIA-DATA, AXIA-AUDIT-SECURITY]"

ACCEPTANCE_GATES = [
    "business_requirements_approved",
    "api_and_data_contracts_reviewed",
    "identity_and_authorization_verified",
    "persistence_and_migrations_tested",
    "unit_integration_contract_security_and_e2e_tests_pass",
    "monitoring_backup_restore_and_rollback_verified",
    "legal_regulatory_and_owner_approvals_recorded",
    "end_to_end_user_acceptance_signed",
]


def q(value: str) -> str:
    """Chaîne YAML entre guillemets einfaches, échappée."""
    return "'" + value.replace("'", "''") + "'"


def parse_specs(root: Path) -> dict[str, dict[str, str]]:
    doc = (root / "docs" / "PLATFORM-SPECIFICATIONS.md").read_text(encoding="utf-8")
    rows: dict[str, dict[str, str]] = {}
    for line in doc.splitlines():
        m = re.match(r"\|\s*(MP\d{2})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
        if not m:
            continue
        code, name, perimeter, data_class = m.groups()
        rows[code] = {
            "name": name.strip(),
            "perimeter": perimeter.strip(),
            "data_classification": data_class.strip(),
        }
    return rows


def state_of(readme: str) -> tuple[str, str]:
    """Extrait l'état réel et le degré d'avancement depuis la section « État réel »."""
    m = re.search(r"## État réel\s*\n+(.*?)(?:\n## |\Z)", readme, re.DOTALL)
    paragraph = " ".join(m.group(1).split()) if m else ""
    low = paragraph.lower()
    if "prototype sandbox" in low:
        return "SANDBOX_PROTOTYPE", paragraph
    if "contrat métier validable" in low:
        return "CONTRACT_ONLY", paragraph
    if "structure initiale" in low:
        return "SCAFFOLD_ONLY", paragraph
    return "SCAFFOLD_ONLY", paragraph or "État non documenté dans le README de la plateforme."


def domain_component(root: Path, code: str) -> tuple[str, str, list[str]]:
    path = root / "backend" / "app" / "platforms" / code.lower() / "domain.py"
    text = path.read_text(encoding="utf-8")
    classes = re.findall(r"^class\s+([A-Za-z_][A-Za-z0-9_]*)", text, re.M)
    fields = re.findall(r"^\s{4}([a-z_][a-z0-9_]*)\s*:", text, re.M)
    return (classes[0] if classes else ""), path.relative_to(root).as_posix(), fields


def yaml_for(code: str, root: Path, spec: dict[str, str]) -> str:
    readme = (root / "platforms" / code / "README.md").read_text(encoding="utf-8")
    name_line = readme.splitlines()[0].strip()
    name = re.sub(r"^#\s*" + code + r"\s*—\s*", "", name_line) or spec.get("name", code)
    state, state_text = state_of(readme)
    component, component_file, fields = domain_component(root, code)
    lines = [
        "# AXIA PLATFORM COMPLETION SPEC",
        f"# Généré par scripts/platforms/complete_platforms.py le 2026-12-29",
        f"platform_id: {q(code)}",
        f"canonical_name: {q(name)}",
        f"status: {state}",
        f"implementation_status: {state}",
        "product_owner: null  # [À FOURNIR]",
        "business_scope:",
        f"  - {q(spec.get('perimeter', ''))}",
        "user_roles: []  # [À FOURNIR] : rôles à valider par le propriétaire",
        "user_journeys: []  # [À FOURNIR]",
        f"data_classification: {q(spec.get('data_classification', ''))}",
        f"real_state: {q(state_text)}",
        f"domain_model: {q(component_file)}",
        f"domain_component: {q(component)}",
        "domain_fields: [" + ", ".join(q(f) for f in fields) + "]",
        f"sandbox_service: {q('backend/app/platforms/sandbox_services.py')}",
        "sandbox_service_class: 'PlatformSandboxService'",
        "real_world_operations_enabled: false",
        f"web_application: {q('platforms/' + code + '/web')}",
        f"api_contracts: {q('platforms/' + code + '/api')}",
        f"domain_folder: {q('platforms/' + code + '/domain')}",
        f"tests: {q('platforms/' + code + '/tests')}",
        f"required_transversal_services: {TRANVERSAL}",
        "jurisdictions: []  # [À FOURNIR]",
        "external_providers: []  # [À FOURNIR]",
        "provider_contracts_verified: false",
        "acceptance_gates:",
    ]
    lines += [f"  - {gate}" for gate in ACCEPTANCE_GATES]
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    specs = parse_specs(root)
    if len(specs) != 20:
        print(f"20 plateformes attendues dans PLATFORM-SPECIFICATIONS.md, {len(specs)} lues", file=sys.stderr)
        return 1

    written = 0
    for i in range(1, 21):
        code = f"MP{i:02d}"
        out = root / "platforms" / code / "PLATFORM_COMPLETION.yaml"
        if not out.is_file():
            print(f"Manifeste absent : {out}", file=sys.stderr)
            return 1
        content = yaml_for(code, root, specs[code])
        current = out.read_text(encoding="utf-8")
        if current == content:
            continue
        written += 1
        if args.dry_run:
            print(f"[dry-run] {out.relative_to(root)} -> {len(content)} octets")
        else:
            out.write_text(content, encoding="utf-8")
    print(f"Manifestes mis à jour : {written} / 20")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
