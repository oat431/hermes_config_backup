# File search with Everything as an MCP server

Windows only. Needs the program Everything (voidtools), running, and Python 3.11 or newer. Install the library with `pipx install "everyfile[mcp]"`.

Save as `everyfile_mcp_server.py` in the Hermes home:

```python
import json

from everyfile import Everything
from mcp.server.mcpserver import MCPServer   # MCP 1.x: from mcp.server.fastmcp import FastMCP as MCPServer

mcp = MCPServer("everyfile")


@mcp.tool()
def search_files(query: str, max_results: int = 50, sort: str = "name",
                 descending: bool = False, match_path: bool = False, regex: bool = False) -> str:
    """Find files and folders by name on all drives. Uses the search syntax of Everything."""
    cursor = Everything().search(query, sort=sort, descending=descending, limit=max_results,
                                 match_path=match_path, regex=regex)
    results = [row.to_dict() for row in cursor]
    return json.dumps({"results": results, "count": len(results), "total": cursor.total},
                      default=str, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run()
```

Entry in `config.yaml`, with the Python of the pipx environment:

```yaml
mcp_servers:
  everyfile:
    command: "C:/Users/<you>/AppData/Local/pipx/pipx/venvs/everyfile/Scripts/python.exe"
    args: ["C:/Users/<you>/AppData/Local/hermes/everyfile_mcp_server.py"]
    lazy: true
    idle_timeout_seconds: 900
```

| Fault | Cause |
|---|---|
| `No module named 'mcp.server.fastmcp'` | MCP 2.x renamed it. Use the import above |
| `'await' outside async function` | A tool that uses `await` has to be `async def` |
| No results at all | Everything isn't running |

It searches names, not contents. For contents use `rg`.
