import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forge import route, card
from mcp.server.fastmcp import FastMCP

server = FastMCP('Intent Forge')
server.tool(description='Suggest specialist IDs for a brief. Never executes it.')(route)
server.tool(description='Read a built-in specialist guide by exact ID.')(card)

if __name__ == '__main__':
    server.run(transport='stdio')
