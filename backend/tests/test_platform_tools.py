from app.core.platform_tools import PLATFORM_REFERENCES, PLATFORM_TOOLS, list_platform_tools


def test_platform_tool_catalog_covers_all_canonical_platforms():
    assert set(PLATFORM_TOOLS) == {f"MP{number:02d}" for number in range(1, 21)}


def test_catalogue_entries_are_discoverable_but_not_executable():
    for code in PLATFORM_TOOLS:
        tools = list_platform_tools(code)
        assert tools
        assert len({tool["tool_id"] for tool in tools}) == len(tools)
        assert all(tool["status"] == "planned" for tool in tools)
        assert all(tool["implemented"] is False for tool in tools)
        assert all(tool["execution_enabled"] is False for tool in tools)
        assert PLATFORM_REFERENCES[code]
        assert all(reference["url"].startswith("https://") for reference in PLATFORM_REFERENCES[code])
