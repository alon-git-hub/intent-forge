# Pick a specialist

Send one Raw link with your brief for a focused review. These are original guides, not third-party software.

| ID | Method | Chat link |
|---|---|---|
| `blender` | [Blender scene](cards/blender.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/blender.md) |
| `textures` | [PBR materials](cards/textures.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/textures.md) |
| `geometry` | [Geometry nodes](cards/geometry.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/geometry.md) |
| `rig` | [Rigging](cards/rig.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/rig.md) |
| `animation` | [Animation](cards/animation.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/animation.md) |
| `render` | [Lighting and render](cards/render.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/render.md) |
| `web3d` | [Web 3D delivery](cards/web3d.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/web3d.md) |
| `ui` | [UI UX Pro Max](cards/ui.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/ui.md) |
| `type` | [Typography and RTL](cards/type.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/type.md) |
| `access` | [Accessibility](cards/access.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/access.md) |
| `graphics` | [Graphic composition](cards/graphics.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/graphics.md) |
| `motion` | [Interface motion](cards/motion.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/motion.md) |
| `figma` | [Figma handoff](cards/figma.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/figma.md) |
| `charts` | [Data visualization](cards/charts.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/charts.md) |
| `search` | [Evidence search](cards/search.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/search.md) |
| `ai` | [AI model choice](cards/ai.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/ai.md) |
| `asr` | [Transcription](cards/asr.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/asr.md) |
| `speech` | [Voice synthesis](cards/speech.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/speech.md) |
| `image` | [AI imagery](cards/image.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/image.md) |
| `video` | [Video production](cards/video.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/video.md) |
| `code` | [Minimal implementation](cards/code.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/code.md) |
| `compat` | [REA compatibility](cards/compat.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/compat.md) |
| `security` | [Defensive review](cards/security.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/security.md) |
| `mcp` | [MCP integration](cards/mcp.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/mcp.md) |
| `qa` | [Independent QA](cards/qa.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/qa.md) |
| `sound` | [Sound design](cards/sound.md) | [Raw](https://raw.githubusercontent.com/alon-git-hub/intent-forge/main/cards/sound.md) |

## Built-in or external

Two different things live in this repository. Keeping them apart prevents a promise the files cannot keep.

| What | Runs with no install | Notes |
|---|---|---|
| `skills/*/SKILL.md` | Yes, in any chat that can read text | Instructions only. They route, review and rewrite; they never install or run software |
| `tools/forge.py` | Yes, standard library only | Offline routing: `python tools/forge.py "<brief>"`. Advisory, never executes the brief |
| `tools/server.py`, `tools/studio_server.py` | Yes, needs Python and the `mcp` package | Local MCP server exposing `route`, `card`, `find_tools`, `make_sound` |
| `tools/sound.py` | Yes, standard library only | Renders short WAV presets. The only bundled media generator |
| `tools/doctor.py`, `tools/toolbox.py` | Yes, standard library only | Report what is installed and what a category needs. They do not install anything |
| `tools/benchmark.py`, `tools/check*.py` | Yes, standard library only | Measure routing and validate packaging. No network |
| `cards/*.md`, `guides/*.md`, `RADAR.md` | Read only | Documented external programs, models and MCP servers with official links. Nothing here is bundled or licensed to you |
| Blender, ffmpeg, Figma, GitHub MCP, Playwright, Hugging Face | **No** | Third-party software. Install it yourself and follow its own license and terms |

A card may name a tool you do not have. The card still describes the method; the method is what the repository provides.
