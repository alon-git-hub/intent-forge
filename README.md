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
| Give GameX a precise original game brief | [Game art direction](skills/game-art-direction/SKILL.md): framing, silhouettes, texture scale and controlled repair |
| Transfer a website's design language | [Site art direction](skills/site-art-direction/SKILL.md): layout, type, surfaces and responsive states |
| Repair a lumpy Blender model | [Model review](skills/model-review/SKILL.md): distinguish shape, topology, shading and material issues |

Try: “Use visual-reference and model-review. Compare my mesh renders with the reference. Write a correction prompt that preserves the rig and fixes only the silhouette.”

[Editorial checks](TESTS.md) · [Design sources](RESEARCH.md) · [Offline security and visual checks](REFERENCE.md#local-evidence-tools)
