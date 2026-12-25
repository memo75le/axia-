from __future__ import annotations

import csv
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "completion" / "generate-filling-sheets.py"
SPEC = importlib.util.spec_from_file_location("axia_completion_generator", SCRIPT)
GEN = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(GEN)


class CompletionGeneratorTests(unittest.TestCase):
    def test_stable_ids_are_deterministic_and_path_specific(self):
        self.assertEqual(GEN.stable_id("apps/demo/index.html"), GEN.stable_id("apps/demo/index.html"))
        self.assertNotEqual(GEN.stable_id("apps/demo/index.html"), GEN.stable_id("apps/other/index.html"))

    def test_scan_detects_empty_placeholder_and_empty_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "backend").mkdir()
            (root / "backend" / "zero.py").write_text("", encoding="utf-8")
            (root / "apps").mkdir()
            (root / "apps" / "shell.md").write_text("SCAFFOLD_ONLY\n", encoding="utf-8")
            (root / "platforms" / "empty").mkdir(parents=True)
            (root / "platforms" / "empty" / ".gitkeep").write_text("", encoding="utf-8")
            completion = root / "docs" / "completion"
            completion.mkdir(parents=True)
            manual = [{
                "target_id": "CURATED-1",
                "target_path": "architecture/manual.yaml",
                "target_kind": "file",
                "family": "architecture",
                "status": "SPECIFIED",
                "source_reference": "Notion page",
                "filling_sheet_path": "docs/completion/fiches/CURATED-1.md",
                "scan_method": "manual",
                "notes": "Preserve",
            }]
            with (completion / "REGISTRE-COQUILLES-VIDES.csv").open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=GEN.REGISTRY_FIELDS)
                writer.writeheader()
                writer.writerows(manual)

            with patch.object(GEN, "ROOT", root), patch.object(GEN, "EMPTY_CSV", completion / "REGISTRE-COQUILLES-VIDES.csv"):
                rows = GEN.scan_targets()

            by_path = {row["target_path"]: row for row in rows}
            self.assertIn("backend/zero.py", by_path)
            self.assertEqual(by_path["backend/zero.py"]["status"], "EMPTY")
            self.assertIn("apps/shell.md", by_path)
            self.assertIn("platforms/empty", by_path)
            self.assertIn("architecture/manual.yaml", by_path)
            self.assertEqual(by_path["architecture/manual.yaml"]["target_id"], "CURATED-1")

    def test_generated_sheet_never_claims_operational_status(self):
        row = GEN.row_for("apps/example", "empty_directory", "empty")
        sheet = GEN.render_sheet(row)
        self.assertIn("Cette fiche n'atteste pas", sheet)
        self.assertNotIn("OPERATIONAL", row["status"])


if __name__ == "__main__":
    unittest.main()
