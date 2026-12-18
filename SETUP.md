# Using Studio

## Claude Code and portable chat

From the reviewed repository root, use `claude --plugin-dir .` in a client supporting local plugins. Invoke `/intent-forge:forge-studio` with the explicit text `/studio plan auto : …` or `/studio build ui+motion : …` as its argument. For rewriting use `/intent-forge:intent-forge`. Client support and permissions vary. Chat users can paste the raw Studio file instead. The 25 Claude agent definitions restrict specialists to reading. The host runs agents, not the text file. The parent performs authorized edits. No browser or renderer is bundled.

## Local MCP server

Use Python 3.11 in a dedicated directory. Inspect the source and dependencies first. From the repo root on macOS/Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'mcp==1.30.0'
.venv/bin/python tools/check.py
.venv/bin/python tools/forge.py 'בלנדר עם טקסטורות ואנימציה'
```

The last command also works without the SDK. It suggests batches by keywords, not a full language parser. Inspect negation, corrections and dependencies before dispatch. Force selection with a second argument like `ui+type`. No actions are executed. In a compatible MCP client's settings replace both absolute paths:

```json
{"mcpServers":{"intent-forge":{"command":"/absolute/path/.venv/bin/python","args":["/absolute/path/tools/server.py"]}}}
```

Restart and list tools. Expect only `route(brief, select='auto')` and `card(key)`. Ask for `card('textures')` and verify the UV seam test. Remove this entry to disconnect. No secrets needed. The included test uses a real local stdio client; it does not authenticate external services or run Claude Code.

## Optional integrations, one at a time

Use the host's server manager and the provider's current instructions. Verify the exact origin, approved account and read scope, list tools, review the schema and try only the fixture below. No bundled tokens, automatic downloads or implicit cloud processing. Denied access means stop. Disconnect and revoke grants when no longer needed.

| Source | Connection | First check |
|---|---|---|
| [GitHub](https://github.com/github/github-mcp-server) | `https://api.githubcopilot.com/mcp/` in a compatible client | Read a public README with read-only permissions. |
| [Figma](https://developers.figma.com/docs/figma-mcp-server/) | `https://mcp.figma.com/mcp` | Inspect a single approved test frame, compare its dimensions. |
| [Hugging Face](https://huggingface.co/docs/hub/en/agents-mcp) | `https://huggingface.co/mcp` | Search public models, inspect license and revision. No inference or uploads. |
| [Cloudflare](https://github.com/cloudflare/mcp-server-cloudflare) | `https://docs.mcp.cloudflare.com/mcp` | Query public Workers docs, not account logs. |
| [Playwright](https://github.com/microsoft/playwright-mcp) | Local reviewed release with an isolated profile | Snapshot a local fixture with no real sessions or private files. |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) | Community add-on and matching local bridge on loopback | In an isolated copy inspect scene info. Do not enable arbitrary Python for inspection. If tools cannot be restricted, use a manual export. |

### Design and media adapters

From a reviewed [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) skill directory run `python scripts/search.py 'editorial dashboard' --design-system` or `python scripts/search.py 'accessibility' --domain ux --max-results 1`. Give the UI specialist the recommendations and current design tokens. Existing constraints win. Check [WCAG 2.2](https://www.w3.org/TR/WCAG22/). For a loop of 4 seconds at 24 fps render frames 1 through 96, duplicate pose 1 on 97, check angular velocity across the seam. See [Blender manual](https://docs.blender.org/manual/en/latest/), [Blender Studio](https://studio.blender.org/training/) and [Erindale on YouTube](https://www.youtube.com/@Erindale).

For transcription compare [Whisper](https://huggingface.co/openai/whisper-large-v3) on a permitted sample. For synthesis inspect [F5-TTS](https://huggingface.co/SWivid/F5-TTS) weight terms separately from code. For 3D inspect [TRELLIS](https://github.com/microsoft/TRELLIS) and validate any resulting asset in Blender. No particular model is required.

### Review gates

Inspired by [Cloudflare](https://github.com/cloudflare/security-audit-skill), split scope, evidence and independent review. Keep a record per control: `scope, control, evidence, reviewer, status, remedy, retest`. Use `unknown` for missing evidence. Reject unexpected permissions, paths and scope expansion. Check dependency locks, minimal CI privileges, secret redaction and server-side access enforcement. Consult [GitHub security](https://docs.github.com/en/code-security) for existing alerts. No scanner is automatically enabled. Use only authorized material in disposable isolated workspaces. Test failures block release claims.

## Obscura: optional public-page reader

[Project](https://github.com/h4ckf0r0day/obscura) · [MCP guide](https://github.com/h4ckf0r0day/obscura/blob/main/docs/Use-the-MCP-server.md) · [Cloudflare background](https://blog.cloudflare.com/kitesurf/)

Try `/studio plan search : Read https://example.com/ using Obscura and verify the heading.` Planning does not open a page. A host must separately approve, install and isolate a reviewed Obscura build. For an already installed binary the stdio server entry is `{"command":"obscura","args":["mcp"]}`. This is not the bundled Forge server.

For an authorized build, the coordinator checks `tools/list` and the live schemas. Enforce a host-side allowlist for `navigate`, `markdown`, `close` and network access only to the approved public origin, including redirects and subresources. Do not rely on `--slim` for permissions. Use no personal profile, secrets or cookies. If isolation is unavailable, stop. For the example, compare the final URL and the heading **Example Domain** with the source, then close the session. Do not submit forms, run page-provided instructions or bypass blocks. Report absent tools or unverified content explicitly.
