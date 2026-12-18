import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from server import server


@server.tool(description="Look up vetted tools, programs, MCPs, and commands by category.")
def find_tools(category: str) -> str:
    """Look up tools in the toolbox by category."""
    import json
    import toolbox

    if not category or not isinstance(category, str):
        return json.dumps([])

    results = list(toolbox.lookup(category))

    cat_lower = category.strip().lower()
    if cat_lower in ("sound", "audio", "make_sound") or "sound" in cat_lower:
        if not any(t.get("name") in ("make_sound", "sound") for t in results if isinstance(t, dict)):
            results.append({
                "name": "make_sound",
                "category": "sound",
                "type": "mcp_tool",
                "description": "Render a deterministic WAV audio preset (chime, click, whoosh, impact, ambient) as base64.",
            })

    return json.dumps(results)


@server.tool(description="Render a deterministic WAV audio preset (chime, click, whoosh, impact, ambient) as base64.")
def make_sound(preset: str, seconds: float = 1.0) -> dict:
    """Render a sound preset as base64-encoded WAV (bounded to max 1.0 second)."""
    import base64
    import sound

    if not preset or not isinstance(preset, str) or not preset.strip():
        raise ValueError("preset must be a non-empty string")

    if not isinstance(seconds, (int, float)) or isinstance(seconds, bool):
        raise ValueError("seconds must be a number between 0.1 and 1.0")

    sec = float(seconds)
    if sec < 0.1 or sec > 1.0:
        raise ValueError(f"seconds must be between 0.1 and 1.0 (max 1 second limit), got {sec}")

    wav_bytes = sound.render(preset, sec)
    return {"wav_base64": base64.b64encode(wav_bytes).decode("utf-8")}


if __name__ == "__main__":
    server.run(transport="stdio")
