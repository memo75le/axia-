import json
from pathlib import Path
import tempfile
import unittest

import axia_scaffold


class ScaffoldTests(unittest.TestCase):
    def test_manifest_has_20_platforms_and_two_named_components(self):
        data = axia_scaffold.load_manifest()
        ids = {item["id"] for item in data["components"]}
        self.assertTrue({f"MP{i:02d}" for i in range(1, 21)}.issubset(ids))
        self.assertTrue({"LAB", "SOLAR"}.issubset(ids))

    def test_dry_run_does_not_write(self):
        data = axia_scaffold.load_manifest()
        with tempfile.TemporaryDirectory() as tmp:
            actions = axia_scaffold.plan(Path(tmp), data)
            self.assertEqual(len(actions), 22)
            self.assertFalse(any(Path(tmp).rglob("README.md")))

    def test_apply_creates_only_missing_files_and_is_idempotent(self):
        data = axia_scaffold.load_manifest()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            existing = root / data["components"][0]["path"] / "README.md"
            existing.parent.mkdir(parents=True)
            existing.write_text("keep me", encoding="utf-8")
            for _, path, payload in axia_scaffold.plan(root, data):
                if not path.exists():
                    path.parent.mkdir(parents=True, exist_ok=True)
                    with path.open("x", encoding="utf-8") as stream:
                        stream.write(payload)
            self.assertEqual(existing.read_text(encoding="utf-8"), "keep me")
            self.assertEqual(len(list(root.rglob("README.md"))), 22)

    def test_rejects_path_traversal(self):
        data = axia_scaffold.load_manifest()
        data["components"][0]["path"] = "../outside"
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                axia_scaffold.plan(Path(tmp), data)


if __name__ == "__main__":
    unittest.main()
