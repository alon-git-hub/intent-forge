import argparse
import io
import math
import struct
import sys
import wave
from pathlib import Path

SAMPLE_RATE = 44100
TARGET_AMP = 28000.0  # Safe 16-bit PCM scaling (~85% full scale)

PRESETS = {"chime", "click", "whoosh", "impact", "ambient"}


def render(preset: str, seconds: float = 1.0) -> bytes:
    """Render a deterministic WAV audio file as bytes for a given preset and duration.

    Args:
        preset: Name of the audio preset ('chime', 'click', 'whoosh', 'impact', 'ambient').
        seconds: Duration in seconds, bounded between 0.1 and 5.0.

    Returns:
        bytes: Raw WAV file content.

    Raises:
        ValueError: If preset is invalid or seconds is out of bounds [0.1, 5.0].
    """
    if not isinstance(seconds, (int, float)) or isinstance(seconds, bool):
        raise ValueError(f"seconds must be a float or int between 0.1 and 5.0, got {type(seconds).__name__}")

    seconds = float(seconds)
    if seconds < 0.1 or seconds > 5.0:
        raise ValueError(f"seconds must be between 0.1 and 5.0, got {seconds}")

    preset_clean = str(preset).strip().lower()
    if preset_clean not in PRESETS:
        raise ValueError(f"Unknown preset '{preset}'. Valid presets are: {', '.join(sorted(PRESETS))}")

    num_samples = int(SAMPLE_RATE * seconds)
    samples = []

    if preset_clean == "chime":
        # Bright metallic chime with overtones and exponential decay
        freqs = [880.0, 1760.0, 2640.0, 3520.0]
        weights = [0.5, 0.3, 0.15, 0.05]
        decay_rate = 3.0 / seconds
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            attack = min(1.0, t / 0.005)
            decay = math.exp(-t * decay_rate)
            env = attack * decay
            sig = sum(w * math.sin(2.0 * math.pi * f * t) for f, w in zip(freqs, weights))
            samples.append(sig * env)

    elif preset_clean == "click":
        # Short transient click pop (transient decay < 0.03s)
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            if t < 0.03:
                decay = math.exp(-t * 200.0)
                freq = 2500.0 * math.exp(-t * 100.0) + 200.0
                phase = 2.0 * math.pi * freq * t
                sig = math.sin(phase) + 0.3 * math.sin(phase * 1.5)
                samples.append(sig * decay)
            else:
                samples.append(0.0)

    elif preset_clean == "whoosh":
        # Frequency and pseudo-noise sweep whoosh
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            norm_t = t / seconds
            env = math.sin(math.pi * norm_t) ** 2
            freq = 150.0 + 650.0 * math.sin(math.pi * norm_t)
            pseudo_noise = math.sin(123456.789 * (i + 1))
            tone = math.sin(2.0 * math.pi * freq * t)
            sig = 0.6 * tone + 0.4 * pseudo_noise
            samples.append(sig * env)

    elif preset_clean == "impact":
        # Low frequency bass drop + transient attack
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            decay = math.exp(-t * (6.0 / seconds))
            freq = 45.0 + 205.0 * math.exp(-t * 30.0)
            tone = math.sin(2.0 * math.pi * freq * t)
            click_part = math.sin(98765.4321 * (i + 1)) * math.exp(-t * 150.0) if t < 0.02 else 0.0
            sig = tone + 0.5 * click_part
            samples.append(sig * decay)

    elif preset_clean == "ambient":
        # Soft ambient drone pad chord (Am9) with slow LFO tremolo
        freqs = [220.0, 261.63, 329.63, 392.0, 493.88]
        weights = [0.3, 0.25, 0.2, 0.15, 0.1]
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            norm_t = t / seconds
            env = math.sin(math.pi * norm_t)
            lfo = 0.85 + 0.15 * math.sin(2.0 * math.pi * 0.5 * t)
            sig = sum(w * math.sin(2.0 * math.pi * f * t) for f, w in zip(freqs, weights))
            samples.append(sig * env * lfo)

    # Peak normalization
    max_val = max((abs(s) for s in samples), default=1.0)
    scale = (TARGET_AMP / max_val) if max_val > 0 else 1.0

    pcm_data = bytearray()
    for s in samples:
        val = int(s * scale)
        val = max(-32768, min(32767, val))
        pcm_data.extend(struct.pack("<h", val))

    out_buffer = io.BytesIO()
    with wave.open(out_buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(SAMPLE_RATE)
        wav_file.writeframes(pcm_data)

    return out_buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description="Render deterministic WAV audio presets.")
    parser.add_argument("preset", type=str, help="Audio preset name (chime, click, whoosh, impact, ambient)")
    parser.add_argument("output", type=str, help="Output WAV file path")
    parser.add_argument("--seconds", type=float, default=1.0, help="Duration in seconds (0.1 to 5.0)")

    args = parser.parse_args()

    out_path = Path(args.output)
    if out_path.exists():
        sys.stderr.write(f"Error: Output file '{args.output}' already exists. Overwrite not allowed.\n")
        sys.exit(1)

    try:
        data = render(args.preset, args.seconds)
    except ValueError as e:
        sys.stderr.write(f"Error: {e}\n")
        sys.exit(1)

    try:
        out_path.write_bytes(data)
        print(f"Rendered preset '{args.preset}' ({args.seconds}s) to {args.output}")
    except Exception as e:
        sys.stderr.write(f"Error writing file: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
