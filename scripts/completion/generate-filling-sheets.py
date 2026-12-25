#!/usr/bin/env python3
"""Generate one traceable filling sheet per empty/scaffold target.

Run from repository root: python3 scripts/completion/generate-filling-sheets.py
Only docs/completion outputs are written. Source files are never modified.
"""
from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "completion"
SHEETS = OUT / "fiches"
EMPTY_CSV = OUT / "REGISTRE-COQUILLES-VIDES.csv"
SHEETS_CSV = OUT / "REGISTRE-FICHES-REMPLISSAGE.csv"

SKIP_DIRS = {
    ".git", ".github-cache", ".venv", "venv", "node_modules",
    "__pycache__", ".pytest_cache", ".mypy_cache", "dist", "build",
    ".next", ".turbo", "coverage",
}
PLACEHOLDER = re.compile(
    r"(SCAFFOLD_ONLY|TODO:|TO_BE_IMPLEMENTED|IMPLEMENTATION_PENDING|"
    r"PLACEHOLDER|À COMPLÉTER|A COMPLETER|FILL ME|NOT IMPLEMENTED)",
    re.IGNORECASE,
)
TEXT_SUFFIXES = {
    ".md", ".txt", ".py", ".js", ".mjs", ".ts", ".tsx", ".jsx",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".html", ".css",
    ".sql", ".sh", ".xml", ".csv",
}
REGISTRY_FIELDS = [
    "target_id", "target_path", "target_kind", "family", "status",
    "source_reference", "filling_sheet_path", "scan_method", "notes",
]


def stable_id(path: str) -> str:
    digest = hashlib.sha256(path.encode("utf-8")).hexdigest()[:12].upper()
    return f"AXIA-SHELL-{digest}"


def classify(path: str) -> str:
    p = path.lower()
    if p.startswith("architecture/"):
        return "architecture"
    if p.startswith("agents/") or p.startswith(".github/agents/"):
        return "agents"
    if p.startswith(".github/skills/"):
        return "skills"
    if p.startswith("backend/") or p.startswith("services/"):
        return "backend"
    if p.startswith("apps/") or p.startswith("mobile/"):
        return "applications"
    if p.startswith("platforms/"):
        return "platforms"
    if p.startswith("ai/"):
        return "ai"
    if p.startswith("docs/"):
        return "documentation"
    return "repository"


def row_for(path: str, kind: str, note: str) -> dict[str, str]:
    sid = stable_id(path)
    return {
        "target_id": sid,
        "target_path": path,
        "target_kind": kind,
        "family": classify(path),
        "status": "EMPTY" if kind in {"empty_file", "empty_directory"} else "SPECIFIED",
        "source_reference": "À relier à la page/bloc Notion exact",
        "filling_sheet_path": f"docs/completion/fiches/{sid}.md",
        "scan_method": "automated-repository-scan",
        "notes": note,
    }


def scan_targets() -> list[dict[str, str]]:
    found: dict[str, dict[str, str]] = {}
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT).as_posix()
        parts = Path(rel).parts
        if any(part in SKIP_DIRS for part in parts) or rel.startswith("docs/completion/"):
            continue
        if path.is_file():
            if path.name == ".gitkeep":
                continue
            try:
                size = path.stat().st_size
            except OSError:
                continue
            kind = ""
            note = ""
            if size == 0:
                kind, note = "empty_file", "Fichier de taille nulle; préserver puis spécifier son contenu attendu."
            elif path.suffix.lower() in TEXT_SUFFIXES and size <= 2_000_000:
                try:
                    content = path.read_text(encoding="utf-8", errors="replace")
                except OSError:
                    continue
                if PLACEHOLDER.search(content):
                    kind, note = "placeholder_file", "Marqueur de coquille détecté; confirmer le besoin et remplacer par une implémentation testée."
            if kind:
                found[rel] = row_for(rel, kind, note)
        elif path.is_dir():
            try:
                children = list(path.iterdir())
            except OSError:
                continue
            if children and all(
                child.name == ".gitkeep" or (child.is_file() and child.stat().st_size == 0)
                for child in children
            ):
                found[rel] = row_for(
                    rel, "empty_directory",
                    "Répertoire vide ou ne contenant que des marqueurs; préserver la structure et spécifier les livrables.",
                )

    # Preserve the hand-curated source-reconciliation rows on every run.
    if EMPTY_CSV.exists():
        try:
            with EMPTY_CSV.open(newline="", encoding="utf-8") as stream:
                for row in csv.DictReader(stream):
                    if row.get("target_path"):
                        found.setdefault(row["target_path"], row)
        except (OSError, csv.Error):
            raise RuntimeError(f"Cannot read existing curated registry: {EMPTY_CSV}")
    return sorted(found.values(), key=lambda row: row["target_path"])


def render_sheet(row: dict[str, str]) -> str:
    return f"""# Fiche de remplissage — {row['target_id']}

> Générée automatiquement. Statut initial : {row['status']}. Cette fiche n'atteste pas qu'une fonctionnalité existe.

## Identité
- ID : {row['target_id']}
- Cible : `{row['target_path']}`
- Type détecté : {row['target_kind']}
- Famille : {row['family']}
- Statut : {row['status']}

## Source et décision
- Page Notion exacte : À renseigner; ne pas inventer de référence.
- Bloc / sous-page / pièce jointe : À relever.
- Version/date de la source : À renseigner.
- Décision produit ou architecture : À valider.
- Conflits avec d'autres sources : À documenter.

## Objectif et comportement attendu
- Problème résolu :
- Acteurs et permissions :
- Entrées / sorties :
- Règles métier :
- Cas nominaux, limites et erreurs :
- Hors périmètre :

## Dépendances et contrats
- Parent / enfants :
- APIs / événements :
- Données et schémas :
- Dépendances internes / externes :
- Compatibilité et versionnement :

## Sécurité et conformité
- Authentification / autorisation :
- Données sensibles :
- Gestion des secrets :
- Menaces / abus :
- Contrôles humains et obligations :

## Livrables et tests
- Fichiers à créer / modifier :
- Tests unitaires :
- Tests d'intégration / contrat :
- Tests sécurité / performance :
- Commandes reproductibles :
- Critères d'acceptation :
  - [ ] Source et besoin confirmés.
  - [ ] Implémentation réelle présente.
  - [ ] TODO et réponses simulées critiques supprimés.
  - [ ] Tests pertinents réussis.
  - [ ] Intégration et observabilité prouvées.
  - [ ] Revue humaine enregistrée.

## Preuves et risques
- Commits :
- CI / tests :
- Environnement :
- Logs expurgés / captures :
- Risques et blocages :
- Validateur / date :

## Historique
| Date | Changement | Auteur / validateur |
|---|---|---|
| À renseigner | Fiche générée; cible source inchangée | Générateur AXIA |
"""


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    rows = scan_targets()
    SHEETS.mkdir(parents=True, exist_ok=True)
    for row in rows:
        sheet = ROOT / row["filling_sheet_path"]
        if not sheet.exists():
            sheet.write_text(render_sheet(row), encoding="utf-8")
    write_csv(EMPTY_CSV, rows, REGISTRY_FIELDS)
    sheet_rows = [
        {
            "target_id": row["target_id"],
            "filling_sheet_path": row["filling_sheet_path"],
            "source_of_truth": row["source_reference"],
            "required_owner": "À attribuer",
            "required_tests": "Unitaires; intégration; contrat; sécurité selon risque",
            "acceptance_gate": "Besoin confirmé, code réel, tests réussis, preuve d'intégration et revue",
            "initial_status": row["status"],
        }
        for row in rows
    ]
    write_csv(
        SHEETS_CSV,
        sheet_rows,
        [
            "target_id", "filling_sheet_path", "source_of_truth",
            "required_owner", "required_tests", "acceptance_gate", "initial_status",
        ],
    )
    print(f"targets={len(rows)}")
    print(f"unique_sheets={sum(1 for row in rows if (ROOT / row['filling_sheet_path']).exists())}")
    print(f"empty_registry={EMPTY_CSV.relative_to(ROOT)}")
    print(f"filling_registry={SHEETS_CSV.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
