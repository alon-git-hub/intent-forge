import asyncio, sys, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from forge import CARDS, route, card
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

root = Path(__file__).resolve().parents[1]
assert len(CARDS) == 26
for key, item in CARDS.items():
    assert route('x', key)['specialists'] == [key]
    for folder, stem in [('agents', 'forge-'), ('cards', '')]:
        assert item['check'] in (root / folder / (stem + key + '.md')).read_text(encoding='utf8')
    assert item['procedure'] in (root / 'skills/forge-studio/SKILL.md').read_text(encoding='utf8')

assert route('בלנדר טקסטורות אנימציה')['specialists'] == ['blender', 'textures', 'animation']
assert route('UI/UX without motion')['specialists'] == ['ui']
assert route('"/studio build blender"')['specialists'] == []
assert max(map(len, route('x', '+'.join(CARDS))['batches'])) == 4

async def check():
    async with stdio_client(StdioServerParameters(command=sys.executable, args=[str(root / 'tools/server.py')])) as (r, w):
        async with ClientSession(r, w) as client:
            await client.initialize()

            # 1. MCP Tool List Schema & Compatibility
            tools = (await client.list_tools()).tools
            assert {t.name for t in tools} == {'route', 'card'}
            tool_map = {t.name: t for t in tools}

            route_tool = tool_map['route']
            assert route_tool.description == 'Suggest specialist IDs for a brief. Never executes it.'
            assert route_tool.inputSchema['type'] == 'object'
            assert 'brief' in route_tool.inputSchema.get('required', [])
            assert route_tool.inputSchema['properties']['brief']['type'] == 'string'
            assert route_tool.inputSchema['properties']['select']['type'] == 'string'
            assert route_tool.inputSchema['properties']['select'].get('default') == 'auto'

            card_tool = tool_map['card']
            assert card_tool.description == 'Read a built-in specialist guide by exact ID.'
            assert card_tool.inputSchema['type'] == 'object'
            assert 'key' in card_tool.inputSchema.get('required', [])
            assert card_tool.inputSchema['properties']['key']['type'] == 'string'

            # 2. Tool Calls & Response Payload Schema Compatibility
            for name, args, expected in [('card', {'key': 'textures'}, card('textures')), ('route', {'brief': 'בלנדר'}, route('בלנדר'))]:
                out = await client.call_tool(name, args)
                assert not out.isError and json.loads(out.content[0].text) == expected

            out_card = await client.call_tool('card', {'key': 'textures'})
            card_obj = json.loads(out_card.content[0].text)
            assert {'name', 'keywords', 'procedure', 'check'}.issubset(card_obj.keys())
            assert isinstance(card_obj['name'], str) and isinstance(card_obj['keywords'], list)

            out_route = await client.call_tool('route', {'brief': 'בלנדר'})
            route_obj = json.loads(out_route.content[0].text)
            assert {'advisory_only', 'review_negation_and_scope', 'specialists', 'batches'}.issubset(route_obj.keys())
            assert route_obj['advisory_only'] is True and isinstance(route_obj['specialists'], list)

            # 3. Invalid Arguments & Error Handling Checks
            invalid_cases = [
                ('card', {'key': '../README.md'}, 'path traversal'),
                ('card', {'key': 'unknown_specialist_xyz'}, 'unknown key'),
                ('card', {}, 'missing key arg'),
                ('card', {'key': ''}, 'empty key'),
                ('card', {'key': 123}, 'numeric key'),
                ('card', {'key': None}, 'null key'),
                ('card', {'key': ['textures']}, 'array key'),
                ('route', {}, 'missing brief arg'),
                ('route', {'brief': ''}, 'empty brief'),
                ('route', {'brief': '   '}, 'whitespace brief'),
                ('route', {'brief': 'a' * 20001}, 'overly long brief'),
                ('route', {'brief': 'test', 'select': 'unknown_specialist'}, 'unknown select key'),
                ('route', {'brief': 123}, 'numeric brief'),
                ('route', {'brief': None}, 'null brief'),
                ('route', {'brief': ['test']}, 'array brief'),
                ('route', {'brief': 'test', 'select': 123}, 'numeric select'),
                ('route', {'brief': 'test', 'select': None}, 'null select'),
            ]
            for tool_name, args, label in invalid_cases:
                res = await client.call_tool(tool_name, args)
                assert res.isError, f"Expected isError=True for {label} ({tool_name}, {args})"
                assert len(res.content) > 0 and res.content[0].type == 'text' and len(res.content[0].text) > 0

            # 4. Repeatability & Determinism Checks
            for _ in range(5):
                rep_card = await client.call_tool('card', {'key': 'textures'})
                assert json.loads(rep_card.content[0].text) == card('textures')
                rep_route = await client.call_tool('route', {'brief': 'בלנדר'})
                assert json.loads(rep_route.content[0].text) == route('בלנדר')

            # 5. Call State Isolation Checks (error call followed by valid call)
            bad_card = await client.call_tool('card', {'key': 'invalid_key'})
            assert bad_card.isError
            good_card = await client.call_tool('card', {'key': 'blender'})
            assert not good_card.isError and json.loads(good_card.content[0].text) == card('blender')

            bad_route = await client.call_tool('route', {'brief': ''})
            assert bad_route.isError
            good_route = await client.call_tool('route', {'brief': 'animation'})
            assert not good_route.isError and json.loads(good_route.content[0].text) == route('animation')

    # 6. Session Isolation Checks (multiple separate client sessions)
    for _ in range(2):
        async with stdio_client(StdioServerParameters(command=sys.executable, args=[str(root / 'tools/server.py')])) as (r, w):
            async with ClientSession(r, w) as client:
                await client.initialize()
                out = await client.call_tool('card', {'key': 'textures'})
                assert not out.isError and json.loads(out.content[0].text) == card('textures')

asyncio.run(check())
print('PASS: 26 roles, card parity, routing, batch bound, MCP initialize/list/route/card/schema/invalid args/repeatability/isolation')
