"""Static profile checks, never connects to a service."""
import json
from pathlib import Path
p=Path(__file__).resolve().parent
expected={'ai':'https://huggingface.co/mcp','docs':'https://docs.mcp.cloudflare.com/mcp','development':'https://api.githubcopilot.com/mcp/','design':'https://mcp.figma.com/mcp','forge-local':None}
if {f.stem for f in p.glob('*.json')}!=set(expected):raise ValueError('Unexpected profile set')
for k,url in expected.items():
    entry={'type':'http','url':url} if url else {'command':'python','args':['tools/studio_server.py']}
    if k=='development':entry['headers']={'X-MCP-Readonly':'true'}
    if json.loads((p/(k+'.json')).read_text())!={'mcpServers':{k:entry}}:raise ValueError('Unexpected profile: '+k)
if not (p.parent/'tools/studio_server.py').is_file():raise ValueError('Missing local server')
print('PASS: isolated local and four remote profile definitions; no network access tested')
