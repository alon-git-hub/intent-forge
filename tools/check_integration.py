#!/usr/bin/env python3
"""
Independent integration check for Intent Forge.

Verifies that the pieces actually fit together, end to end, with no network:

1. profiles/forge-local.json points at an existing local server that exposes
   find_tools and make_sound (the extended server, not the two-tool one).
2. Every specialist has a card file, an agent file, a toolbox entry and a
   LIBRARY.md row.
3. The MCP server named by the profile starts over stdio and returns real WAV
   audio for several presets and durations: RIFF header, wave module decodes it,
   non-silent PCM with a dominant tone, and never longer than one second.
4. tools/doctor.py runs offline and emits JSON.
5. tools/check_studio.py and tools/benchmark.py self-tests pass.
6. Every domain guide exists, has official links, and is reachable from the docs.
7. tools/toolbox.json keeps documented external software separate from built-in
   tools: external entries carry an https link, a command and requirements;
   built-in entries point at a file that exists in this repository.
8. README keeps a single install entry and points at every local surface.
9. The newest case file was written after routing work stopped: it must load,
   score, and never leave a plain request with an empty specialist list.
10. No obvious secrets or personal addresses in tracked text files.
11. Public documentation is English; Hebrew is allowed only in test data and
    explicit bilingual examples.

Usage: python tools/check_integration.py [--verbose]
Exit code 0 means every check passed.
"""

from __future__ import annotations

import asyncio
import base64
import io
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
VERBOSE = "--verbose" in sys.argv

SECRET_PATTERNS = [
    ("openai-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("github token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("aws access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("google api key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("personal mailbox", re.compile(r"[\w.+-]+@(?:gmail|hotmail|outlook|yahoo|walla|012)\.[A-Za-z.]{2,}")),
]

DOCS_ENGLISH = ["LIBRARY.md", "RADAR.md", "RESEARCH.md", "SETUP.md", "README.md",
                "profiles/README.md"] + [f"guides/{p.name}" for p in sorted((ROOT / "guides").glob("*.md"))]

REQUIRED_GUIDES = {"3d", "audio", "design", "development", "data", "media", "research", "discoveries"}
NEWEST_CASES = ROOT / "tests" / "fresh4-12.json"

failures: list[str] = []
passes: list[str] = []


def ok(name: str, detail: str = "") -> None:
    passes.append(name)
    print(f"PASS: {name}{(' - ' + detail) if VERBOSE and detail else ''}")


def fail(name: str, detail: str) -> None:
    failures.append(f"{name}: {detail}")
    print(f"FAIL: {name} - {detail}")


def check_profile_wiring() -> None:
    profile = json.loads((ROOT / "profiles/forge-local.json").read_text(encoding="utf-8"))
    servers = profile.get("mcpServers") or {}
    if not servers:
        return fail("profile wiring", "no mcpServers in profiles/forge-local.json")
    for name, spec in servers.items():
        args = spec.get("args") or []
        scripts = [a for a in args if str(a).endswith(".py")]
        if not scripts:
            return fail("profile wiring", f"{name} has no python script argument")
        target = (ROOT / scripts[0]).resolve()
        if not target.is_file():
            return fail("profile wiring", f"{name} points at missing file {scripts[0]}")
        source = target.read_text(encoding="utf-8")
        extended = "find_tools" in source and "make_sound" in source
        if extended:
            ok("profile wiring", f"{name} -> {scripts[0]} (extended server)")
        else:
            # the extended server imports the base one; accept only that shape
            if "from server import server" in source and "find_tools" in source:
                ok("profile wiring", f"{name} -> {scripts[0]} (imports base server)")
            else:
                fail("profile wiring", f"{name} -> {scripts[0]} is not the extended server")


def check_specialist_parity() -> None:
    cards = json.loads((TOOLS / "cards.json").read_text(encoding="utf-8"))
    toolbox = json.loads((TOOLS / "toolbox.json").read_text(encoding="utf-8"))
    library = (ROOT / "LIBRARY.md").read_text(encoding="utf-8")
    missing = {"card": [], "agent": [], "toolbox": [], "library": []}
    for key in cards:
        if not (ROOT / "cards" / f"{key}.md").is_file():
            missing["card"].append(key)
        if not (ROOT / "agents" / f"forge-{key}.md").is_file():
            missing["agent"].append(key)
        if not toolbox.get(key):
            missing["toolbox"].append(key)
        if f"| `{key}` |" not in library:
            missing["library"].append(key)
    for kind, keys in missing.items():
        if keys:
            fail("specialist parity", f"missing {kind} for {', '.join(keys)}")
    if not any(missing.values()):
        ok("specialist parity", f"{len(cards)} specialists wired across card, agent, toolbox, LIBRARY")


def check_real_wav() -> None:
    """Render several presets over the real MCP stdio server and decode each one."""
    profile = json.loads((ROOT / "profiles/forge-local.json").read_text(encoding="utf-8"))
    spec = next(iter(profile["mcpServers"].values()))
    script = (ROOT / spec["args"][-1]).resolve()
    wanted = [("click", 0.12), ("whoosh", 0.45), ("impact", 0.8), ("chime", 1.0)]

    async def run() -> dict:
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client

        params = StdioServerParameters(command=sys.executable, args=[str(script)], cwd=str(ROOT))
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = {t.name for t in (await session.list_tools()).tools}
                needed = {"route", "card", "find_tools", "make_sound"}
                if not needed <= tools:
                    raise RuntimeError(f"server tools missing: {sorted(needed - tools)}")
                rendered = {}
                for preset, seconds in wanted:
                    sound = await session.call_tool("make_sound", {"preset": preset, "seconds": seconds})
                    payload = sound.structuredContent or {}
                    if not payload:
                        text = " ".join(getattr(c, "text", "") for c in sound.content)
                        payload = json.loads(text)
                    if isinstance(payload, dict) and isinstance(payload.get("result"), dict):
                        payload = payload["result"]
                    rendered[preset] = payload.get("wav_base64", "")
                found = await session.call_tool("find_tools", {"category": "sound"})
                builtin = await session.call_tool("find_tools", {"category": "builtin"})
                return {"wav": rendered, "tools": sorted(tools),
                        "found": bool(getattr(found, "content", None)),
                        "builtin": bool(getattr(builtin, "content", None))}

    try:
        result = asyncio.run(run())
    except Exception as exc:
        return fail("real WAV over MCP", f"{type(exc).__name__}: {exc}")

    if not result["found"] or not result["builtin"]:
        return fail("real WAV over MCP", "find_tools returned no content")

    details = []
    for preset, seconds in wanted:
        raw = base64.b64decode(result["wav"][preset])
        if not raw.startswith(b"RIFF") or raw[8:12] != b"WAVE":
            return fail("real WAV over MCP", f"{preset} is not a RIFF/WAVE file")
        with wave.open(io.BytesIO(raw)) as handle:
            frames, rate = handle.getnframes(), handle.getframerate()
            channels, width = handle.getnchannels(), handle.getsampwidth()
            pcm = handle.readframes(frames)
        duration = frames / rate if rate else 0
        if duration <= 0 or duration > 1.01:
            return fail("real WAV over MCP", f"{preset} duration {duration:.3f}s outside 0-1s")
        samples = [int.from_bytes(pcm[i:i + width], "little", signed=True)
                   for i in range(0, len(pcm) - width + 1, width)]
        peak = max(abs(v) for v in samples) if samples else 0
        rms = (sum(v * v for v in samples) / max(len(samples), 1)) ** 0.5
        if peak == 0 or rms < 100:
            return fail("real WAV over MCP", f"{preset} is silent or near silent")
        crossings = sum(1 for a, b in zip(samples, samples[1:]) if (a < 0) != (b < 0))
        approx_hz = crossings / 2 / duration
        if preset == "chime" and not 200 <= approx_hz <= 5000:
            return fail("real WAV over MCP", f"chime tone at {approx_hz:.0f}Hz is implausible")
        details.append(f"{preset} {duration:.2f}s {len(raw)}B {approx_hz:.0f}Hz")
    ok("real WAV over MCP", "; ".join(details))


def check_guides() -> None:
    guides = sorted((ROOT / "guides").glob("*.md"))
    names = {g.stem for g in guides}
    if not REQUIRED_GUIDES <= names:
        return fail("guides", f"missing: {', '.join(sorted(REQUIRED_GUIDES - names))}")
    docs = "".join((ROOT / name).read_text(encoding="utf-8") for name in ("README.md", "LIBRARY.md", "SETUP.md"))
    thin, unreferenced, no_links = [], [], []
    for guide in guides:
        text = guide.read_text(encoding="utf-8")
        if len(text.splitlines()) < 150:
            thin.append(guide.stem)
        if f"guides/{guide.name}" not in docs and f"guides/{guide.stem}" not in docs:
            unreferenced.append(guide.stem)
        if len(re.findall(r"https://", text)) < 3:
            no_links.append(guide.stem)
    problems = []
    if thin:
        problems.append(f"under 150 lines: {', '.join(thin)}")
    if unreferenced:
        problems.append(f"not linked from docs: {', '.join(unreferenced)}")
    if no_links:
        problems.append(f"under 3 official links: {', '.join(no_links)}")
    if problems:
        fail("guides", "; ".join(problems))
    else:
        ok("guides", f"{len(guides)} domain guides with links, all referenced")


def check_builtin_vs_external() -> None:
    toolbox = json.loads((TOOLS / "toolbox.json").read_text(encoding="utf-8"))
    library = (ROOT / "LIBRARY.md").read_text(encoding="utf-8")
    problems = []
    if "Built-in or external" not in library:
        problems.append("LIBRARY.md lost its built-in versus external section")
    external = builtin = 0
    for category, items in toolbox.items():
        if not items:
            problems.append(f"empty category {category}")
            continue
        for item in items:
            name = item.get("name", "?")
            origin = item.get("origin")
            if origin == "builtin":
                builtin += 1
                target = ROOT / str(item.get("path", ""))
                if not item.get("path") or not target.is_file():
                    problems.append(f"{name} is builtin but has no existing path")
                if item.get("official_url"):
                    problems.append(f"{name} is builtin but claims an external URL")
            elif origin == "external":
                external += 1
                if not str(item.get("official_url", "")).startswith("https://"):
                    problems.append(f"{name} has no https official link")
                for field in ("command", "requirements"):
                    if not str(item.get(field, "")).strip():
                        problems.append(f"{name} is missing {field}")
            else:
                problems.append(f"{name} has no origin")
    if not (external and builtin):
        problems.append("toolbox needs both external and built-in entries")
    if problems:
        fail("builtin versus external", "; ".join(problems[:5]))
    else:
        ok("builtin versus external", f"{external} documented external, {builtin} built-in")


def check_readme_entry() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    problems = []
    clones = readme.count("git clone")
    installs = readme.count("install_skills.py")
    if clones != 1:
        problems.append(f"{clones} clone commands (expected one)")
    if installs != 1:
        problems.append(f"{installs} install entry points (expected one)")
    for surface in ("tools/studio_server.py", "tools/sound.py", "tools/doctor.py",
                    "tools/toolbox.py", "profiles/forge-local.json", "guides/", "tools/benchmark.py"):
        if surface not in readme:
            problems.append(f"README does not mention {surface}")
    if problems:
        fail("readme entry", "; ".join(problems))
    else:
        ok("readme entry", "one install path, every local surface listed")


def check_new_examples() -> None:
    if not NEWEST_CASES.is_file():
        return fail("new held-out cases", f"missing {NEWEST_CASES.name}")
    cases = json.loads(NEWEST_CASES.read_text(encoding="utf-8"))
    if not isinstance(cases, list) or len(cases) < 12:
        return fail("new held-out cases", "expected at least 12 cases")
    sys.path.insert(0, str(TOOLS))
    import forge  # noqa: PLC0415 - local import keeps the check self-contained

    empty, exact = [], 0
    for case in cases:
        brief, expected = case["brief"], sorted(case["expected"])
        got = sorted(forge.route(brief)["specialists"])
        if expected and not got:
            empty.append(brief[:40])
        if got == expected:
            exact += 1
    if empty:
        return fail("new held-out cases", f"empty route for: {'; '.join(empty[:3])}")
    ok("new held-out cases", f"{exact}/{len(cases)} exact, no empty routes")


def check_doctor() -> None:
    proc = subprocess.run([sys.executable, str(TOOLS / "doctor.py"), "--json"],
                          capture_output=True, text=True, cwd=str(ROOT), timeout=120)
    if proc.returncode != 0:
        return fail("doctor", f"exit {proc.returncode}: {proc.stderr.strip()[:200]}")
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return fail("doctor", "output is not JSON")
    if not isinstance(data, dict) or not data:
        return fail("doctor", "empty report")
    ok("doctor", f"{len(data)} sections reported offline")


def check_studio() -> None:
    proc = subprocess.run([sys.executable, str(TOOLS / "check_studio.py")],
                          capture_output=True, text=True, cwd=str(ROOT), timeout=180)
    if proc.returncode != 0:
        tail = (proc.stdout + proc.stderr).strip().splitlines()[-1:] or [f"exit {proc.returncode}"]
        return fail("studio server", tail[0][:200])
    ok("studio server", "route, card, find_tools and make_sound over real stdio")


def check_benchmark() -> None:
    proc = subprocess.run([sys.executable, str(TOOLS / "benchmark.py"), "--self-test"],
                          capture_output=True, text=True, cwd=str(ROOT), timeout=120)
    if proc.returncode != 0:
        return fail("benchmark self-test", proc.stderr.strip()[:200] or f"exit {proc.returncode}")
    ok("benchmark self-test")


def check_secrets() -> None:
    hits = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() in {".wav", ".png", ".jpg", ".jpeg", ".gif", ".zip", ".pyc"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for label, pattern in SECRET_PATTERNS:
            for match in pattern.finditer(text):
                hits.append(f"{path.relative_to(ROOT)}: {label}")  # never print the value
    if hits:
        fail("secret scan", "; ".join(sorted(set(hits))[:5]))
    else:
        ok("secret scan", "no keys, tokens or personal mailboxes in text files")


def check_english_docs() -> None:
    """Prose must be English. Hebrew is allowed in code, quoted examples and RTL samples."""
    hebrew = re.compile(r"[\u0590-\u05fe]")
    offenders = []
    for rel in DOCS_ENGLISH:
        path = ROOT / rel
        if not path.is_file():
            offenders.append(f"{rel} (missing)")
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)          # fenced code
        text = re.sub(r"`[^`\n]*`", "", text)                       # inline code
        text = re.sub(r"<!--.*?-->", "", text, flags=re.S)         # comments
        bad = []
        for line in text.splitlines():
            if not hebrew.search(line):
                continue
            if 'dir="rtl"' in line or "<bdi" in line or line.lstrip().startswith("<"):
                continue                                            # RTL markup sample
            bad.append(line)
        if bad:
            offenders.append(f"{rel} ({len(bad)} Hebrew prose lines)")
    if offenders:
        fail("english docs", ", ".join(offenders))
    else:
        ok("english docs", f"{len(DOCS_ENGLISH)} public documents are English")


def main() -> int:
    print(f"Integration check: {ROOT}")
    check_profile_wiring()
    check_specialist_parity()
    check_real_wav()
    check_guides()
    check_builtin_vs_external()
    check_readme_entry()
    check_new_examples()
    check_doctor()
    check_studio()
    check_benchmark()
    check_secrets()
    check_english_docs()
    print(f"\n{len(passes)} passed, {len(failures)} failed")
    if failures:
        for item in failures:
            print(f"  - {item}")
        return 1
    print("PASS: integration check")
    return 0


if __name__ == "__main__":
    sys.exit(main())
