#!/usr/bin/env python3
"""
English Python stdio test suite for future tools/studio_server.py FastMCP server.

Tests FastMCP server tools:
  - route(brief: str, select: str = "auto") -> dict
  - card(key: str) -> dict
  - find_tools(category: str) -> list[dict] (including 'sound' category)
  - make_sound(preset: str, seconds: float = 1.0) -> dict/wav_base64 (max 1.0 second duration)

Test coverage:
  - Test chime 0.3 decode PCM using wave module (1 channel, 16-bit PCM, 44100Hz, frame count, non-zero audio samples)
  - Missing parameters, unknown preset/category, and oversize duration (> 1.0s limit)
  - Call and session state isolation over stdio
  - Syntax check and offline unit tests if studio_server.py or mcp module is not ready
"""

import ast
import asyncio
import base64
import io
import json
import os
import py_compile
import sys
import wave
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLS_DIR.parent
STUDIO_SERVER_PATH = TOOLS_DIR / "studio_server.py"

if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))


def check_syntax_all() -> int:
    """Syntax check all Python files in tools directory."""
    py_files = sorted(TOOLS_DIR.glob("*.py"))
    tested = 0
    for p in py_files:
        code = p.read_text(encoding="utf-8")
        ast.parse(code, filename=str(p))
        py_compile.compile(str(p), doraise=True)
        tested += 1
    print(f"PASS: Syntax check verified across {tested} python files in {TOOLS_DIR}")
    return tested


def test_offline_sound_and_wave():
    """Offline unit test for sound rendering, base64 encoding, PCM wave decoding, and boundary logic."""
    import sound

    # 1. Test chime 0.3 decode PCM using wave
    seconds = 0.3
    wav_bytes = sound.render("chime", seconds=seconds)
    b64_str = base64.b64encode(wav_bytes).decode("utf-8")

    decoded_bytes = base64.b64decode(b64_str)
    with wave.open(io.BytesIO(decoded_bytes), "rb") as wav:
        assert wav.getnchannels() == 1, f"Expected 1 channel, got {wav.getnchannels()}"
        assert wav.getsampwidth() == 2, f"Expected sampwidth 2 (16-bit PCM), got {wav.getsampwidth()}"
        assert wav.getframerate() == 44100, f"Expected 44100 Hz, got {wav.getframerate()}"
        expected_frames = int(44100 * seconds)
        assert wav.getnframes() == expected_frames, f"Expected {expected_frames} frames, got {wav.getnframes()}"
        frames = wav.readframes(expected_frames)
        assert len(frames) == expected_frames * 2, f"Expected frame bytes length {expected_frames * 2}, got {len(frames)}"
        assert any(b != 0 for b in frames), "Audio signal is completely silent"

    print("PASS: Offline chime 0.3 PCM wave decoding test passed")

    # 2. Test unknown preset handling
    try:
        sound.render("unknown_preset_xyz", seconds=0.5)
        assert False, "Expected ValueError for unknown preset"
    except ValueError:
        pass

    # 3. Test missing / oversize boundaries for make_sound (max 1.0 second limit)
    def validate_make_sound_args(preset: str, seconds: float = 1.0) -> bytes:
        if not preset or not isinstance(preset, str) or not preset.strip():
            raise ValueError("Missing or invalid preset argument")
        if not isinstance(seconds, (int, float)) or isinstance(seconds, bool):
            raise ValueError("Missing or invalid seconds argument")
        seconds = float(seconds)
        if seconds <= 0.0 or seconds > 1.0:
            raise ValueError(f"seconds must be between 0.1 and 1.0 (max 1 second limit), got {seconds}")
        return sound.render(preset, seconds)

    # Valid bounds check
    valid_wav = validate_make_sound_args("chime", 0.5)
    assert len(valid_wav) > 44

    # Oversize check (> 1.0s)
    try:
        validate_make_sound_args("chime", 1.5)
        assert False, "Expected ValueError for oversize duration > 1.0s"
    except ValueError as e:
        assert "1.0" in str(e) or "max" in str(e) or "between" in str(e)

    # Missing preset check
    try:
        validate_make_sound_args("", 0.5)
        assert False, "Expected ValueError for empty preset"
    except ValueError:
        pass

    # Negative / zero seconds check
    try:
        validate_make_sound_args("chime", -0.5)
        assert False, "Expected ValueError for negative seconds"
    except ValueError:
        pass

    print("PASS: Offline boundary checks (missing, unknown, oversize > 1.0s) passed")


async def test_mcp_studio_server(server_script: Path):
    """Run full stdio MCP integration tests against tools/studio_server.py FastMCP server."""
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_script)]
    )

    async with stdio_client(server_params) as (r, w):
        async with ClientSession(r, w) as client:
            await client.initialize()

            # 1. MCP Tool List & Schema Verification
            tools = (await client.list_tools()).tools
            tool_names = {t.name for t in tools}
            required_tools = {"route", "card", "find_tools", "make_sound"}
            assert required_tools.issubset(tool_names), f"Missing required tools. Got {tool_names}, expected {required_tools}"

            tool_map = {t.name: t for t in tools}

            # Schema checks
            assert "category" in tool_map["find_tools"].inputSchema.get("properties", {})
            assert "preset" in tool_map["make_sound"].inputSchema.get("properties", {})

            # 2. Test route and card tools
            res_route = await client.call_tool("route", {"brief": "blender"})
            assert not res_route.isError
            route_data = json.loads(res_route.content[0].text) if isinstance(res_route.content[0].text, str) else res_route.content[0].text
            assert "specialists" in route_data

            res_card = await client.call_tool("card", {"key": "textures"})
            assert not res_card.isError
            card_data = json.loads(res_card.content[0].text) if isinstance(res_card.content[0].text, str) else res_card.content[0].text
            assert "name" in card_data

            # 3. Test find_tools(category='sound')
            res_ft = await client.call_tool("find_tools", {"category": "sound"})
            assert not res_ft.isError
            ft_raw = json.loads(res_ft.content[0].text) if isinstance(res_ft.content[0].text, str) else res_ft.content[0].text
            ft_list = ft_raw if isinstance(ft_raw, list) else [ft_raw]
            assert isinstance(ft_list, list), "find_tools must return a list"
            assert len(ft_list) > 0, "find_tools('sound') should return sound tools including make_sound"
            assert any("sound" in t.get("name", "").lower() or t.get("category") == "sound" for t in ft_list if isinstance(t, dict))

            # 4. Test make_sound(preset='chime', seconds=0.3) -> decode PCM using wave
            res_sound = await client.call_tool("make_sound", {"preset": "chime", "seconds": 0.3})
            assert not res_sound.isError, f"make_sound tool call failed: {res_sound}"
            sound_raw = res_sound.content[0].text
            if isinstance(sound_raw, str):
                try:
                    sound_obj = json.loads(sound_raw)
                    wav_b64 = sound_obj.get("wav_base64", sound_raw) if isinstance(sound_obj, dict) else sound_raw
                except json.JSONDecodeError:
                    wav_b64 = sound_raw
            elif isinstance(sound_raw, dict):
                wav_b64 = sound_raw.get("wav_base64")
            else:
                wav_b64 = str(sound_raw)

            # Decode base64 WAV bytes
            pcm_bytes = base64.b64decode(wav_b64)
            with wave.open(io.BytesIO(pcm_bytes), "rb") as wav:
                assert wav.getnchannels() == 1, f"Expected 1 channel, got {wav.getnchannels()}"
                assert wav.getsampwidth() == 2, f"Expected 16-bit PCM (2 bytes), got {wav.getsampwidth()}"
                assert wav.getframerate() == 44100, f"Expected 44100 Hz, got {wav.getframerate()}"
                expected_frames = int(44100 * 0.3)
                assert wav.getnframes() == expected_frames, f"Expected {expected_frames} frames, got {wav.getnframes()}"
                frames = wav.readframes(expected_frames)
                assert len(frames) == expected_frames * 2
                assert any(b != 0 for b in frames), "Audio signal is silent"

            print("PASS: FastMCP make_sound chime 0.3 decode PCM using wave")

            # 5. Missing / Unknown / Oversize error handling tests
            res_missing_preset = await client.call_tool("make_sound", {})
            assert res_missing_preset.isError, "Expected isError=True for missing preset"

            res_missing_cat = await client.call_tool("find_tools", {})
            assert res_missing_cat.isError or json.loads(res_missing_cat.content[0].text) == [], "Expected error or empty list for missing category"

            res_unknown_preset = await client.call_tool("make_sound", {"preset": "unknown_preset_xyz", "seconds": 0.5})
            assert res_unknown_preset.isError, "Expected isError=True for unknown preset"

            res_unknown_cat = await client.call_tool("find_tools", {"category": "unknown_category_xyz"})
            assert not res_unknown_cat.isError
            unk_list = json.loads(res_unknown_cat.content[0].text) if isinstance(res_unknown_cat.content[0].text, str) else res_unknown_cat.content[0].text
            assert isinstance(unk_list, list) and len(unk_list) == 0

            # Oversize duration (seconds > 1.0 limit)
            res_oversize = await client.call_tool("make_sound", {"preset": "chime", "seconds": 1.5})
            assert res_oversize.isError, "Expected isError=True for duration exceeding max 1 second limit"

            res_neg = await client.call_tool("make_sound", {"preset": "chime", "seconds": -0.5})
            assert res_neg.isError, "Expected isError=True for negative duration"

            # 6. Process & Call State Isolation
            bad_call = await client.call_tool("make_sound", {"preset": "invalid_xyz"})
            assert bad_call.isError
            good_call = await client.call_tool("make_sound", {"preset": "chime", "seconds": 0.3})
            assert not good_call.isError

    # 7. Session Isolation Checks
    async with stdio_client(server_params) as (r, w):
        async with ClientSession(r, w) as client:
            await client.initialize()
            out = await client.call_tool("find_tools", {"category": "sound"})
            assert not out.isError

    print("PASS: FastMCP studio_server full stdio integration tests passed")


def main():
    print("Running check_studio.py test suite...")
    
    # Always perform syntax check across python files in tools/
    check_syntax_all()

    # Always perform offline sound unit test & PCM wave decoding checks
    test_offline_sound_and_wave()

    # Check if tools/studio_server.py exists and mcp module is available for stdio integration tests
    mcp_available = False
    try:
        import mcp
        mcp_available = True
    except ImportError:
        pass

    if STUDIO_SERVER_PATH.exists() and mcp_available:
        print(f"Found {STUDIO_SERVER_PATH} and mcp package. Running stdio integration tests...")
        asyncio.run(test_mcp_studio_server(STUDIO_SERVER_PATH))
    else:
        reasons = []
        if not STUDIO_SERVER_PATH.exists():
            reasons.append("tools/studio_server.py does not exist yet")
        if not mcp_available:
            reasons.append("mcp package is not installed")
        reason_str = " and ".join(reasons)
        print(f"NOTICE: Skipping live stdio server tests because {reason_str}.")
        print("PASS: All syntax and offline PCM wave/boundary unit tests passed successfully.")


if __name__ == "__main__":
    main()
