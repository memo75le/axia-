import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "models" / "registry.json"

class ModelRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTRY.read_text(encoding="utf-8"))

    def test_registry_contains_six_unique_models(self):
        models = self.data["models"]
        self.assertEqual(len(models), 6)
        self.assertEqual(len({item["id"] for item in models}), 6)

    def test_all_models_have_license_and_upstream_sources(self):
        for item in self.data["models"]:
            with self.subTest(model=item["id"]):
                self.assertEqual(item["license"], "Apache-2.0")
                self.assertTrue(item["huggingface"].startswith("https://huggingface.co/"))
                self.assertTrue(item["ollama_page"].startswith("https://ollama.com/library/"))
                self.assertEqual(item["id"], item["ollama"])

    def test_registry_forbids_committing_weights(self):
        self.assertFalse(self.data["policy"]["weights_in_git"])
        self.assertEqual(self.data["policy"]["download_runtime"], "Ollama")

    def test_default_model_is_in_registry(self):
        ids = {item["id"] for item in self.data["models"]}
        self.assertIn(self.data["default_model"], ids)

if __name__ == "__main__":
    unittest.main()
