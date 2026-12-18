#!/usr/bin/env python3
"""Safe AXIA workspace scaffolder. Dry-run by default; never overwrites files."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = Path(__file__).with_name("manifest.json")
ALLOWED_STATUSES = {"planned", "development", "beta", "operational"}


def load_manifest():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if data.get("version") != "1.0.0":
        raise ValueError("Unsupported manifest version")
    seen = set()
    for item in data.get("components", []):
        component_id, rel = item.get("id"), item.get("path")
        if not component_id or component_id in seen:
            raise ValueError(f"Missing or duplicate component id: {component_id}")
        seen.add(component_id)
        if item.get("status") not in ALLOWED_STATUSES:
            raise ValueError(f"Invalid status for {component_id}")
        path = Path(rel or "")
        if path.is_absolute() or ".." in path.parts or not rel:
            raise ValueError(f"Unsafe component path: {rel}")
    return data


def render_readme(org, item):
    return (
        f"# {item['name']} ({item['id']})\n\n"
        f"Organisation : {org}\n"
        f"État déclaré : **{item['status']}**\n\n"
        "Ce répertoire est un espace de travail généré par le moteur AXIA.\n"
        "Aucune fonctionnalité n'est considérée comme opérationnelle par la seule "
        "présence de ce fichier. Ajouter ici le périmètre, les dépendances, "
        "les contrôles de sécurité et les tests avant toute mise en service.\n"
    )


def plan(root: Path, data):
    actions = []
    for item in data["components"]:
        target = (root / item["path"]).resolve()
        if root.resolve() not in target.parents:
            raise ValueError(f"Target escapes workspace: {item['path']}")
        readme = target / "README.md"
        if readme.exists():
            actions.append(("skip", readme, "already exists; never overwrite"))
        else:
            actions.append(("create", readme, render_readme(data["organization"], item)))
    return actions


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="workspace root")
    parser.add_argument("--apply", action="store_true", help="write missing README files")
    args = parser.parse_args(argv)
    data = load_manifest()
    actions = plan(args.root, data)
    created = skipped = 0
    for action, path, payload in actions:
        if action == "skip":
            skipped += 1
            print(f"SKIP   {path}: {payload}")
            continue
        print(f"CREATE {path}")
        if args.apply:
            path.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive create protects against races and existing files.
            try:
                with path.open("x", encoding="utf-8") as stream:
                    stream.write(payload)
                created += 1
            except FileExistsError:
                skipped += 1
                print(f"SKIP   {path}: appeared during execution")
    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"{mode}: {created} created, {skipped} skipped, {len(actions)} planned")
    return 0


if __name__ == "__main__":
    sys.exit(main())
