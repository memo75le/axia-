import json

import pytest

from app.core.platform_agent_runtime import InvalidAgentProposal, validate_code_proposal


def test_validate_code_proposal_prefixes_paths_with_selected_platform():
    proposal = validate_code_proposal(
        json.dumps(
            {
                "summary": "Add a domain module",
                "files": [{"path": "domain/wallet.py", "content": "class Wallet: pass\n"}],
            }
        ),
        "MP01",
    )

    assert proposal == {
        "summary": "Add a domain module",
        "files": [
            {
                "path": "platforms/MP01/domain/wallet.py",
                "content": "class Wallet: pass\n",
            }
        ],
    }


@pytest.mark.parametrize(
    "path",
    ["../main.py", "api/../../main.py", "/api/main.py", "api\\main.py", "README.md"],
)
def test_validate_code_proposal_rejects_paths_outside_platform_areas(path):
    output = json.dumps(
        {"summary": "Attempt path escape", "files": [{"path": path, "content": "bad"}]}
    )

    with pytest.raises(InvalidAgentProposal):
        validate_code_proposal(output, "MP01")


def test_validate_code_proposal_rejects_oversized_content():
    output = json.dumps(
        {
            "summary": "Too large",
            "files": [{"path": "api/large.py", "content": "x" * 64_001}],
        }
    )

    with pytest.raises(InvalidAgentProposal, match="64 KB"):
        validate_code_proposal(output, "MP01")
