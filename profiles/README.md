# Isolated task profiles

Inspect the selected JSON before using it. Trust only reviewed code. No automatic installs. Secrets do not belong in these files. Use a clean environment and a dedicated project. Start from the repository root with the MCP Python environment active and check that `python` resolves to that interpreter. Use a Claude Code version supporting [MCP](https://code.claude.com/docs/en/mcp) and the [isolation flags](https://code.claude.com/docs/en/cli-reference).

```sh
python profiles/validate_profiles.py
python tools/check_studio.py
claude --strict-mcp-config --mcp-config ./profiles/forge-local.json
```

`forge-local` runs `tools/studio_server.py` locally. Expect route, card, find_tools and make_sound. The client itself can still use a paid model or other tools. Strict MCP configuration restricts MCP sources only. Exit the session to drop the profile. Confirm `/mcp` lists only the intended provider before using tools.

**Remote alternatives, not defaults.** Replace the filename only after approving the service, project, account and data sharing. Verify access in the provider's own UI, check costs, use least privilege and stop on missing or unexpected identity. No remote session is established by installation. Never reuse a different account to resolve a failure. Disconnect and revoke grants at the provider when done.

* `docs.json`: [Cloudflare Docs](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/). Public documentation queries only.
* `ai.json`: [Hugging Face](https://huggingface.co/docs/hub/en/agents-mcp). Inspect a public model card. Do not invoke inference by default.
* `design.json`: [Figma](https://developers.figma.com/docs/figma-mcp-server/). Inspect one approved frame after authentication. Restrict tools in the client.
* `development.json`: [GitHub](https://github.com/github/github-mcp-server). Requests read-only mode; verify actual permissions and tools before use. Do not rely on a header alone.
