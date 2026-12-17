from collections import Counter

from app.core.platform_agent_catalog import (
    PLATFORM_DOMAINS,
    PLATFORM_ROLE_COUNTS,
    list_platform_agents,
    list_platform_agent_references,
)


def test_catalogue_generates_exactly_300_unique_agent_blueprints_per_platform():
    assert set(PLATFORM_DOMAINS) == {f"MP{number:02d}" for number in range(1, 21)}

    for code in PLATFORM_DOMAINS:
        agents = list_platform_agents(code)
        assert len(agents) == PLATFORM_ROLE_COUNTS["total"] == 300
        assert len({agent["agent_id"] for agent in agents}) == 300
        assert all(agent["platform_code"] == code for agent in agents)
        assert all(agent["status"] == "planned" for agent in agents)
        assert all(agent["execution_enabled"] is False for agent in agents)
        assert all(agent["allowed_tools"] == () for agent in agents)
        assert list_platform_agent_references(code)

        counts = Counter(agent["workstream"] for agent in agents)
        assert sum(counts.values()) == 300
        assert sum(agent["agent_id"].startswith(f"{code}-BUILD-") for agent in agents) == 210
        assert sum(agent["agent_id"].startswith(f"{code}-COORD-") for agent in agents) == 45
        assert sum(agent["agent_id"].startswith(f"{code}-PLATFORM-") for agent in agents) == 30
        assert sum(agent["agent_id"].startswith(f"{code}-SPECIALIST-") for agent in agents) == 15
