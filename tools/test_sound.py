import io
import os
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

# Ensure sound module can be imported
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sound


class TestSound(unittest.TestCase):

    def test_wave_stats_and_presets(self):
        """Test that all supported presets produce valid WAV files matching expected wave stats."""
        presets = ["chime", "click", "whoosh", "impact", "ambient"]
        test_durations = [0.1, 1.0, 5.0]

        for preset in presets:
            for duration in test_durations:
                with self.subTest(preset=preset, duration=duration):
                    data = sound.render(preset, seconds=duration)
                    self.assertIsInstance(data, bytes)
                    self.assertTrue(len(data) > 44)  # WAV header is at least 44 bytes

                    with wave.open(io.BytesIO(data), "rb") as wav:
                        self.assertEqual(wav.getnchannels(), 1)
                        self.assertEqual(wav.getsampwidth(), 2)  # 16-bit PCM
                        self.assertEqual(wav.getframerate(), 44100)
                        expected_frames = int(44100 * duration)
                        self.assertEqual(wav.getnframes(), expected_frames)

                        # Check non-zero audio content
                        frames = wav.readframes(expected_frames)
                        self.assertEqual(len(frames), expected_frames * 2)
                        has_non_zero = any(b != 0 for b in frames)
                        self.assertTrue(has_non_zero, f"Audio frames for preset '{preset}' were completely silent.")

    def test_determinism(self):
        """Test that sound rendering is completely deterministic."""
        for preset in ["chime", "click", "whoosh", "impact", "ambient"]:
            data1 = sound.render(preset, seconds=1.0)
            data2 = sound.render(preset, seconds=1.0)
            self.assertEqual(data1, data2, f"Preset '{preset}' rendering was not deterministic.")

    def test_invalid_inputs(self):
        """Test invalid presets and duration bounds handling."""
        # Invalid presets
        with self.assertRaises(ValueError):
            sound.render("invalid_preset", seconds=1.0)

        with self.assertRaises(ValueError):
            sound.render("", seconds=1.0)

        # Duration below lower bound (< 0.1)
        with self.assertRaises(ValueError):
            sound.render("chime", seconds=0.09)

        with self.assertRaises(ValueError):
            sound.render("chime", seconds=0.0)

        with self.assertRaises(ValueError):
            sound.render("chime", seconds=-1.0)

        # Duration above upper bound (> 5.0)
        with self.assertRaises(ValueError):
            sound.render("chime", seconds=5.01)

        with self.assertRaises(ValueError):
            sound.render("chime", seconds=10.0)

        # Non-numeric seconds
        with self.assertRaises(ValueError):
            sound.render("chime", seconds="invalid")  # type: ignore

        with self.assertRaises(ValueError):
            sound.render("chime", seconds=True)  # type: ignore

    def test_cli_execution_and_no_overwrite(self):
        """Test CLI usage and no-overwrite guard."""
        sound_script = Path(__file__).resolve().parent / "sound.py"

        with tempfile.TemporaryDirectory() as tmpdir:
            out_file = Path(tmpdir) / "demo.wav"

            # 1. First execution creates file successfully
            cmd = [
                sys.executable,
                str(sound_script),
                "chime",
                str(out_file),
                "--seconds",
                "0.5",
            ]
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f"CLI failed unexpectedly: {result.stderr}")
            self.assertTrue(out_file.exists())

            # Verify generated file is valid WAV
            with wave.open(str(out_file), "rb") as wav:
                self.assertEqual(wav.getnframes(), int(44100 * 0.5))

            # 2. Second execution must fail because file exists (no overwrite)
            result_no_overwrite = subprocess.run(cmd, capture_output=True, text=True)
            self.assertNotEqual(result_no_overwrite.returncode, 0)
            self.assertIn("already exists", result_no_overwrite.stderr)


if __name__ == "__main__":
    unittest.main()
