
EXPECTED_TOOLS = {
    "add": False,
    "subtract": False,
    "multiply": False,
    "divide": False,
    "search_files": False,
    "read_file": False,
    "list_tables": False,
    "get_table_schema": False,
    "query_database": False,
    "get_weather": True,
    "convert_currency": True,
    "make_api_request": True,
}


async def test_all_tools_have_complete_annotations(mcp_client):
    async with mcp_client() as client:
        result = await client.list_tools()

    tools = result.tools

    assert len(tools) == 12

    tools_by_name = {tool.name: tool for tool in tools}

    assert set(tools_by_name) == set(EXPECTED_TOOLS)

    for tool_name, expected_open_world in EXPECTED_TOOLS.items():
        tool = tools_by_name[tool_name]
        annotations = tool.annotations

        assert annotations is not None, (
            f"{tool_name} is missing annotations"
        )

        assert annotations.read_only_hint is True
        assert annotations.destructive_hint is False
        assert annotations.idempotent_hint is True
        assert annotations.open_world_hint is expected_open_world
