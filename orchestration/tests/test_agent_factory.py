import unittest

from orchestration.agents.factory import (
    LEVELS, InsufficientTaxonomyCoverage, TaxonomyNode,
    build_agent_profile, generate_profiles
)


def path():
    labels = ["Sciences","Biologie","Biologiste","Biologiste marin","Écologie marine"]
    codes = ["D01","M01","P01","E01","C01"]
    nodes=[]
    parent=None
    for i, level in enumerate(LEVELS):
        nodes.append(TaxonomyNode(
            node_id=f"n{i}",level=level,parent_id=parent,label=labels[i],
            source="ESCO",code_externe=codes[i],source_version="v1",
            source_uri="https://example.invalid/source",confidence=0.99,
            status="valide",validated_by="human-reviewer"
        ))
        parent=f"n{i}"
    return nodes


class AgentFactoryTests(unittest.TestCase):
    def test_profile_is_deterministic_and_has_scoped_tools(self):
        a=build_agent_profile(path())
        b=build_agent_profile(path())
        self.assertEqual(a["agent_id"],b["agent_id"])
        self.assertEqual([x["level"] for x in a["taxonomy_path"]],list(LEVELS))
        self.assertIn("extraire_competences",a["allowed_tools"])
        self.assertIn("shell",a["denied_tools"])

    def test_unvalidated_path_is_rejected(self):
        nodes=path()
        nodes[-1]=TaxonomyNode(**{**nodes[-1].__dict__,"status":"propose","validated_by":None})
        with self.assertRaises(ValueError):
            build_agent_profile(nodes)

    def test_never_fabricates_paths_to_reach_target(self):
        with self.assertRaises(InsufficientTaxonomyCoverage):
            generate_profiles([path()],target_count=3413)


if __name__ == "__main__":
    unittest.main()
