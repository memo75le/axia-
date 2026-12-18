from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
skills = sorted(path.parent for path in root.glob("*/SKILL.md"))

assert len(skills) == 82, len(skills)

catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
assert catalog["platform_count"] == 20
assert catalog["public_api"] is False
assert catalog["frontend"] is False
assert catalog["inter_platform_dependencies"] == []

names = {path.name for path in skills}
required = {
    "u-arch-master",
    "uos-master",
    "uos-algorithms",
    "uos-api-catalog",
    "uos-ultimate",
    "uos-syscall-format",
    "uos-api-path-format",
    "uos-uarch-leaf-format",
    "uos-subsystems-400",
}
assert not (required - names), required - names

catalog_names = [entry["name"] for entry in catalog["skills"]]
assert len(catalog_names) == 82
assert len(set(catalog_names)) == 82
assert set(catalog_names) == names

print(f"PASS: {len(skills)} skill modules")
print("PASS: catalog invariants")
