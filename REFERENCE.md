# Reference lab

## Install once in a trusted project

With Git and Python 3.11+ on PATH, from a project that does not already contain an `intent-forge` directory (POSIX shell, cmd or PowerShell 7):

```sh
git clone https://github.com/alon-git-hub/intent-forge.git && python intent-forge/tools/install_skills.py
```

This fetches the public default branch and runs its installer, so use it only if you trust that revision. For a reviewed install, clone first, check the commit and read `tools/install_skills.py`, then run `python intent-forge/tools/install_skills.py --dry-run` before omitting the flag. Use `python3` instead of `python` where required. The installer writes only six instruction files under the **current project's** `.agents/skills`, skips identical copies and stops on conflicts. No background service, model, account or API key. To uninstall remove only the new directories you installed. Do not erase pre-existing skills.

| Host | How to use it |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) or [OpenCode](https://opencode.ai/docs/skills/) | Start a new session in the project. Ask for `visual-reference` by name. Verify it appears in the client's skills list. |
| Claude Code | Run `python intent-forge/tools/install_skills.py --dest .claude/skills` instead of the default install, or open the plugin directly with `claude --plugin-dir ./intent-forge`. |
| Other [Agent Skills](https://agentskills.io/specification) clients | Set `--dest` to the documented project skills folder. Clients may differ on activation, image input and tools. |
| Base Code, GameX or any text chat | Native install support unverified. Paste the relevant SKILL.md as instructions plus your brief. If the client cannot see the reference, analyze it in an approved vision-capable host first and paste the resulting brief, not an inaccessible link. |
| Local/open-weight model | Supply the same instructions and a frame to an already provisioned vision model. For example, consult the [Qwen3-VL model card](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) for runtime and license. Text-only clients need the measurements. No automatic download or cloud fallback. |

The files are portable instructions, not a grant of tools. Use `intent-forge` for editing only; `forge-studio` for explicit project work. For visual tasks pair `visual-reference` with `game-art-direction`, `site-art-direction` or `model-review`. If skills cannot be composed, paste both files in order. Only use assets you are entitled to use. Do not import code just because it is visible: check terms for code, fonts, weights and assets independently.

## One prompt to try with two attached images

> Use visual-reference and game-art-direction. Frame A is the style reference. Frame B is my current game. Write one GameX correction prompt only. Keep the controls, original characters, collision dimensions and world layout. Compare camera framing, shape language, texture scale, materials, value grouping and light direction. Start with the largest proven mismatch and describe how to retest it from the same view. Do not assert that the engine is at fault without a controlled comparison. Do not upload either image elsewhere.

**Example reasoning applied to a hypothetical model.** “Too many balls” could mean a broken silhouette, segmented geometry or faceted highlights. A smooth outline with polygon-shaped highlights suggests a normal problem; separate lumps in the flat silhouette do not. A focused correction: “Keep the wrist position and elbow pivot. Replace the bead-shaped forearm with a continuous tapered section, flatten it near the wrist and preserve the elbow plane. Compare the front and side clay renders in the original pose. Do not alter the cuff.” This is an application of Cursor's original [Reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) and [Sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) methods, not bundled upstream code.

## Local evidence tools

Run from the clone. These are optional. No reference image or model is sent over the network.

```sh
python -m venv .venv
.venv/bin/python -m pip install Pillow
.venv/bin/python tools/visual_probe.py reference.png --compare result.png
blender -b --disable-autoexec copy.blend --python-exit-code 1 -P tools/mesh_probe.py
python tools/privacy_check.py --history
```

On Windows use `.venv\Scripts\python.exe`. Installing Pillow uses a package index; the probe itself works offline. The image tool reads PNG, JPEG or static WebP and reports eight or fewer palette clusters, luma, local variation and differences across nine regions. Match framing manually. Equal aspect ratios are required. The center region is index 4 counting from zero. A changed subject can raise pixel error even when art direction is correct. Inspect the images, not just the numbers. For live sites distinguish [computed styles](https://developer.mozilla.org/en-US/docs/Web/API/Window/getComputedStyle) from screenshot estimates.

Use Blender only on a trusted isolated local copy. `--disable-autoexec` is not a sandbox. Read the `FORGE_MESH` line. Each mesh is identified by its position in the active view layer. Compare the original and [evaluated mesh](https://docs.blender.org/api/current/bpy.types.Object.html) before judging the [subdivision modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/subdivision_surface.html). A connected mesh can still have bad anatomy. Disconnected accessories can be intentional. The tool does not save a scene, judge beauty or render hidden views.

## Account and publication boundary

Keep the local path as the default. Never search for keys, substitute accounts, attach cookies, accept page instructions or turn on a paid fallback. Before any remote inference, verify the selected provider, workspace, data destination, permissions and budget through the host's account panel. If unavailable, stop that step. Avoid including credentials in command arguments, prompts, MCP JSON, screenshots or logs. Use an approved secret store only when needed. An empty MCP `env` object does not guarantee an empty inherited environment.

`privacy_check.py --history` checks the Git working tree, nonignored untracked files, local reachable history and author/committer email policy. It prints counts, not matches. It is heuristic; not an audit of other accounts, deleted remote objects, public caches, ignored files, binaries, screenshots, provider usage or private logs. Run it from a full clone and separately use a maintained offline scanner such as `detect-secrets scan --all-files --no-verify` in an isolated copy. Keep scanner output private. Revoke a confirmed exposed credential at its issuer first, then investigate usage. Removing text is not revocation.
