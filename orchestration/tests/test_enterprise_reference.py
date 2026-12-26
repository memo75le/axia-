import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_json(relative_path):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


class EnterpriseReferenceTests(unittest.TestCase):
    def test_enterprise_layer_counts_and_identifiers(self):
        data = load_json("architecture/enterprise/enterprise-reference.json")
        self.assertEqual(len(data["platforms"]), 20)
        self.assertEqual([p["code"] for p in data["platforms"]], [f"MP{i:02d}" for i in range(1, 21)])
        self.assertEqual(len(data["transversal_services"]), 8)
        self.assertEqual(len(data["commercial_entities"]), 12)
        self.assertEqual(len(data["systems"]), 56)
        self.assertEqual([s["system_id"] for s in data["systems"]], [f"{i:02d}" for i in range(56)])
        self.assertEqual(len(data["customer_journey"]), 13)
        self.assertEqual([s["stage_id"] for s in data["customer_journey"]], [f"{i:02d}" for i in range(13)])

    def test_domain_registry_is_distinct_from_model_catalog(self):
        domains = load_json("orchestration/agents/domains/registry-27.json")
        models = load_json("orchestration/models/catalog-27.json")
        self.assertEqual(len(domains["domains"]), 27)
        self.assertEqual([d["domain_id"] for d in domains["domains"]], [f"DOM-{i:03d}" for i in range(1, 28)])
        self.assertEqual(len(models["models"]), 27)
        self.assertNotEqual([d["label"] for d in domains["domains"]], [m["requested_name"] for m in models["models"]])
        self.assertTrue(all(d["crosswalk_status"] == "not_mapped" for d in domains["domains"]))
        self.assertTrue(all(not d["external_codes"] for d in domains["domains"]))


if __name__ == "__main__":
    unittest.main()
