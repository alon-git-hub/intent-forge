# Intent Forge

Turn a rough idea into a precise brief without changing the request. For visual work, start from an actual frame and compare the result before rewriting the prompt again.

**[Install and try the reference workflow](REFERENCE.md)** · [Specialists](LIBRARY.md) · [Tools and setup](SETUP.md) · [Research](RADAR.md)

```sh
git clone https://github.com/alon-git-hub/intent-forge.git && python intent-forge/tools/install_skills.py
```

Run from your target project with Git and Python 3.11+. Review the source first if you do not trust the default branch. This installs project-local instruction files for compatible clients, not third-party software. No keys required. For chat-only tools, paste the relevant file below.

| Goal | Start here |
|---|---|
| Improve a prompt without executing it | [Intent Forge](skills/intent-forge/SKILL.md): auto, literal, organize, reframe, sharpen, voice, concise and audit |
| Plan, build or review a project | [Forge Studio](skills/forge-studio/SKILL.md): host-mediated specialist work |
| Extract a visual style from frames | [Visual reference](skills/visual-reference/SKILL.md): measured evidence, estimates and unknowns |
| Give Gameix a precise original game brief | [Game art direction](skills/game-art-direction/SKILL.md): `/forge game-runtime+reframe+sharpen : brief` compares approved art, animation frames and live gameplay without submitting anything |
| Transfer a website's design language | [Site art direction](skills/site-art-direction/SKILL.md): layout, type, surfaces and responsive states |
| Repair a lumpy Blender model | [Model review](skills/model-review/SKILL.md): distinguish shape, topology, shading and material issues |

Try: “Use visual-reference and model-review. Compare my mesh renders with the reference. Write a correction prompt that preserves the rig and fixes only the silhouette.”

[Editorial checks](TESTS.md) · [Design sources](RESEARCH.md) · [Offline security and visual checks](REFERENCE.md#local-evidence-tools)

## Tools, profiles and measured routing

Everything in this section runs offline with the Python standard library. Nothing here installs software or calls a network service. [LIBRARY.md](LIBRARY.md) separates what is built in from what is merely documented.

| Path | What it does |
|---|---|
| `tools/forge.py` | Offline routing: `python tools/forge.py "<brief>"` |
| `tools/benchmark.py` | Exact-set benchmark: `python tools/benchmark.py --baseline ../forge-lab/tools/forge.py` |
| `tools/studio_server.py` | Local MCP server with `route`, `card`, `find_tools`, `make_sound` |
| `tools/sound.py` | Short WAV presets, standard library only |
| `tools/doctor.py` | Reports which external programs and MCP packages are present |
| `tools/toolbox.py` | Vetted tools per category, with official links |
| `profiles/forge-local.json` | MCP config that points at the extended local server |
| `tools/check_integration.py` | End-to-end check: profile wiring, real WAV over MCP, guides, toolbox split, docs, secrets |
| `guides/` | Per-domain recipes, listed below |

Domain guides. Each one covers official tools, install commands, requirements, licences and a read-only smoke test. Everything in them is documented external software, not code that ships here.

| Guide | Covers |
|---|---|
| [3d](guides/3d.md) | Blender, geometry, PBR textures, render, glTF delivery |
| [audio](guides/audio.md) | Music and SFX generation, TTS, stem separation, MCP audio servers |
| [design](guides/design.md) | UI systems, Figma, typography and RTL, icons, accessibility, MCP design review |
| [development](guides/development.md) | Repo automation, browser testing, security audit, code review, MCP development servers |
| [data](guides/data.md) | PDF, spreadsheets, tables, charts and local data analysis |
| [media](guides/media.md) | Image, animation and video generation, reference style analysis, hardware and licences |
| [research](guides/research.md) | Primary sources, evidence trails and reading pages without trusting them |
| [discoveries](guides/discoveries.md) | How candidates were found and screened, with what could not be verified |

Measured on 2026-12-18 with `tools/benchmark.py`, exact set match, candidate against the previous published router:

| Case file | Candidate | Previous router |
|---|---|---|
| `tests/held-en.json` | 17/20 (85%) | 5/20 (25%) |
| `tests/held-he.json` | 12/20 (60%) | 7/20 (35%) |
| `tests/fresh-12.json` | 12/12 (100%) | 3/12 (25%) |
| `tests/fresh2-12.json` | 11/12 (92%) | 4/12 (33%) |
| `tests/fresh3-12.json` | 10/12 (83%) | 7/12 (58%) |
| `tests/fresh4-12.json` | 6/12 (50%) | 4/12 (33%) |

Honest limits. `fresh-12` and `fresh2-12` were written before their gaps were fixed, so their scores are not independent. `fresh3-12` came after that work. `fresh4-12` is the only set written after all tuning stopped, so it is the fairest single estimate, and it is much lower. Exact-set scoring also understates coverage: in five of its six misses the expected specialist was still routed, next to one defensible extra such as `video` for a brief that mentions a video, so 11 of 12 expected lists were fully contained. The genuine miss there is `web3d` for a six-second web-page turntable. Adversarial Hebrew briefs that quote earlier text still confuse routing, and two misses remain in `fresh3-12`: the verb `תמלל` and the hyphenated `micro-interaction`. A router hit means the right specialist list, not a correct answer.

Run every local check together: `python tools/check.py && python tools/check_package.py && python tools/check_integration.py`.
