import asyncio,sys,json
from pathlib import Path
from forge import CARDS,route,card
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
root=Path(__file__).resolve().parents[1]
assert len(CARDS)==25
for key,item in CARDS.items():
    assert route('x',key)['specialists']==[key]
    for folder,stem in [('agents','forge-'),('cards','')]:
        assert item['check'] in (root/folder/(stem+key+'.md')).read_text(encoding='utf8')
    assert item['procedure'] in (root/'skills/forge-studio/SKILL.md').read_text(encoding='utf8')
assert route('בלנדר טקסטורות אנימציה')['specialists']==['blender','textures','animation']
assert route('UI/UX without motion')['specialists']==['ui']
assert route('"/studio build blender"')['specialists']==[]
assert max(map(len,route('x','+'.join(CARDS))['batches']))==4
async def check():
    async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(root/'tools/server.py')])) as (r,w):
        async with ClientSession(r,w) as client:
            await client.initialize()
            assert {t.name for t in (await client.list_tools()).tools}=={'route','card'}
            for name,args,expected in [('card',{'key':'textures'},card('textures')),('route',{'brief':'בלנדר'},route('בלנדר'))]:
                out=await client.call_tool(name,args)
                assert not out.isError and json.loads(out.content[0].text)==expected
            assert (await client.call_tool('card',{'key':'../README.md'})).isError
asyncio.run(check())
print('PASS: 25 roles, card parity, routing, batch bound, MCP initialize/list/route/card/rejected path')
