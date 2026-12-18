# Audio Engineering & AI Audio Guide

A technical reference for official GitHub and Hugging Face tools covering music generation, sound effects (SFX), speech synthesis and voice cloning, stem separation and mixing, and Model Context Protocol (MCP) audio server integrations.

---

## 1. Ecosystem Overview & Architecture Radar

| Modality / Category | Primary Repository | Hugging Face Model / Target | License / SPDX | VRAM / Hardware | Output Spec |
|---|---|---|---|---|---|
| **Music Generation** | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | `facebook/musicgen-small` / `medium` / `stereo-large` | Code: MIT<br>Weights: CC-BY-NC 4.0 | 8GB–16GB VRAM | 32kHz Mono/Stereo |
| **Music Generation** | [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | `stabilityai/stable-audio-open-1.0` | Stability AI Community License | 12GB–16GB VRAM | 44.1kHz Stereo (Max 47s) |
| **Sound Effects (SFX)** | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | `facebook/audiogen-medium` | Code: MIT<br>Weights: CC-BY-NC 4.0 | 8GB–12GB VRAM | 16kHz Mono |
| **Sound Effects (SFX)** | [haoheliu/AudioLDM2](https://github.com/haoheliu/AudioLDM2) | `cvssp/audioldm2` / `audioldm2-music` | CC-BY-NC-SA 4.0 | 10GB–14GB VRAM | 16kHz / 48kHz |
| **Speech (TTS)** | [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | `hexgrad/Kokoro-82M` | Code: Apache-2.0<br>Weights: Apache-2.0 | CPU or <2GB VRAM | 24kHz Mono |
| **Speech (TTS)** | [huggingface/parler-tts](https://github.com/huggingface/parler-tts) | `parler-tts/parler-tts-mini-v1` / `large-v1` | Apache-2.0 | 4GB–10GB VRAM | 44.1kHz Mono |
| **Speech (Voice Clone)** | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | `coqui/XTTS-v2` | CPML (Non-Commercial) | 6GB–8GB VRAM | 24kHz Mono |
| **Speech & Audio (Gen)** | [suno-ai/bark](https://github.com/suno-ai/bark) | `suno/bark` / `suno/bark-small` | MIT | 8GB–12GB VRAM | 24kHz Mono |
| **Stem Separation** | [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | `facebookresearch/demucs` (HTDemucs v4) | MIT | 2GB–4GB VRAM / CPU | 44.1kHz Stereo |
| **Stem Separation** | [deezer/spleeter](https://github.com/deezer/spleeter) | `deezer/spleeter` | MIT | CPU / Light GPU | 44.1kHz Stereo |
| **MCP Integration** | [huggingface/mcp](https://github.com/huggingface/mcp) | `https://huggingface.co/mcp` | Apache-2.0 | Remote / API Proxy | Audio Tools via MCP |
| **MCP Integration** | [aparsoft/kokoro-mcp-server](https://github.com/aparsoft/kokoro-mcp-server) | `aparsoft/kokoro-mcp-server` | Apache-2.0 | Local / CPU | Native Local TTS Tool |

---

## 2. Music Generation

### Meta MusicGen (AudioCraft)
MusicGen is a single-stage auto-regressive Transformer model trained on 20,000 hours of licensed music. It supports text-conditioned generation, melody-conditioned generation, and stereo diffusion.

* **Primary Links**:
  * GitHub: [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft)
  * Hugging Face Models: [facebook/musicgen-small](https://huggingface.co/facebook/musicgen-small), [facebook/musicgen-medium](https://huggingface.co/facebook/musicgen-medium), [facebook/musicgen-stereo-large](https://huggingface.co/facebook/musicgen-stereo-large)
* **Licensing**:
  * Source code: `MIT`
  * Model weights: `CC-BY-NC 4.0` (Non-commercial research and personal use).
* **Setup & Usage**:

```python
import soundfile as sf
import torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration

device = "cuda" if torch.cuda.is_available() else "cpu"

# Load model and processor from Hugging Face Hub
processor = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained(
    "facebook/musicgen-small"
).to(device)

inputs = processor(
    text=[
        "Upbeat 120 BPM synthwave track with driving analog bassline and retro"
        " arpeggios"
    ],
    padding=True,
    return_tensors="pt",
).to(device)

# Generate ~10 seconds of audio (500 tokens at 50Hz frame rate)
audio_values = model.generate(**inputs, max_new_tokens=500)
sampling_rate = model.config.audio_encoder.sampling_rate  # 32000 Hz

# Write waveform to WAV
sf.write("musicgen_output.wav", audio_values[0, 0].cpu().numpy(), sampling_rate)
```

* **Checks & Limitations**:
  * **VRAM Requirements**: `small` (~300M params) needs ~8GB VRAM; `medium` (~1.5B) needs ~12GB VRAM; `large`/`stereo-large` (~3.3B) requires 16GB+ VRAM.
  * **Context Window**: Native window is 30 seconds per pass. Longer generation requires sliding window overlap or continuation.
  * **Licensing Restriction**: Model weights are strictly Non-Commercial (`CC-BY-NC 4.0`). Do not distribute outputs commercially without custom licensing.

---

### Stability AI Stable Audio Open 1.0
Stable Audio Open 1.0 is a latent diffusion model built on a Transformer backbone (DiT) trained on audio from Freesound and the Free Music Archive. It generates variable-length stereo audio up to 47 seconds at 44.1kHz.

* **Primary Links**:
  * GitHub: [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools)
  * Hugging Face Model: [stabilityai/stable-audio-open-1.0](https://huggingface.co/stabilityai/stable-audio-open-1.0)
* **Licensing**:
  * `Stability AI Community License` (Free for non-commercial use, and commercial use for entities with under $1M in annual revenue).
* **Setup & Usage**:

```python
import soundfile as sf
import torch
from diffusers import StableAudioPipeline

pipe = StableAudioPipeline.from_pretrained(
    "stabilityai/stable-audio-open-1.0", torch_dtype=torch.float16
).to("cuda")

prompt = "128 BPM tech house drum loop with warm sub bass and crisp hi-hats"
negative_prompt = "low quality, distorted, muffled, speech, voice"

# Generate 47 seconds of 44.1kHz stereo audio
output = pipe(
    prompt=prompt,
    negative_prompt=negative_prompt,
    num_inference_steps=200,
    audio_end_in_s=47.0,
    generator=torch.Generator("cuda").manual_seed(42),
)

audio = output.audios[0]  # Shape: (channels, samples)
sf.write("stable_audio_output.wav", audio.T, pipe.vae.sampling_rate)
```

* **Checks & Limitations**:
  * **Duration Limit**: Fixed maximum of 47 seconds per generation call.
  * **Audio Format**: Output is 44.1kHz stereo tensor. Ensure audio player supports stereo float32/int16 PCM.
  * **Revenue Cap**: Commercial use allowed only under $1,000,000 USD annual revenue cap without an enterprise license from Stability AI.

---

## 3. Sound Effects (SFX)

### Meta AudioGen
AudioGen is an auto-regressive model trained on sound effects, acoustic scenes, and environmental audio. It excels at synthesizing realistic impacts, Foley, ambient textures, and sound design layers.

* **Primary Links**:
  * GitHub: [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft)
  * Hugging Face Model: [facebook/audiogen-medium](https://huggingface.co/facebook/audiogen-medium)
* **Licensing**:
  * Source code: `MIT`
  * Model weights: `CC-BY-NC 4.0` (Non-commercial).
* **Setup & Usage**:

```python
import soundfile as sf
import torch
from transformers import AutoProcessor, AudiogenForConditionalGeneration

processor = AutoProcessor.from_pretrained("facebook/audiogen-medium")
model = AudiogenForConditionalGeneration.from_pretrained(
    "facebook/audiogen-medium"
).to("cuda")

inputs = processor(
    text=["Submarine active sonar ping reverberating in deep ocean"],
    return_tensors="pt",
).to("cuda")

# Generate ~5 seconds of SFX (250 new tokens)
audio_values = model.generate(**inputs, max_new_tokens=250)
sample_rate = model.config.audio_encoder.sampling_rate  # 16000 Hz

sf.write("audiogen_sfx.wav", audio_values[0, 0].cpu().numpy(), sample_rate)
```

* **Checks & Limitations**:
  * **Sample Rate**: Outputs 16kHz mono audio. Resampling to 44.1kHz or 48kHz is required for film/game engine pipelines.
  * **Duration**: Best results achieved for short sound events (1–10 seconds). Longer durations can degrade signal coherence.

---

### AudioLDM 2
AudioLDM 2 uses text-to-audio latent diffusion with AudioMAE conditioning, generating sound effects, human actions, and ambient soundscapes.

* **Primary Links**:
  * GitHub: [haoheliu/AudioLDM2](https://github.com/haoheliu/AudioLDM2)
  * Hugging Face Models: [cvssp/audioldm2](https://huggingface.co/cvssp/audioldm2), [cvssp/audioldm2-large](https://huggingface.co/cvssp/audioldm2-large)
* **Licensing**:
  * `CC-BY-NC-SA 4.0` (Non-commercial, Share-Alike).
* **Setup & Usage**:

```python
import soundfile as sf
import torch
from diffusers import AudioLDM2Pipeline

pipe = AudioLDM2Pipeline.from_pretrained(
    "cvssp/audioldm2", torch_dtype=torch.float16
).to("cuda")

prompt = "Heavy thunderstorm with rolling thunder rumble and rain falling on wooden deck"
audio = pipe(
    prompt=prompt,
    num_inference_steps=100,
    audio_length_in_s=10.0,
).audios[0]

sf.write("audioldm2_sfx.wav", audio, 16000)
```

* **Checks & Limitations**:
  * **VRAM Footprint**: Requires 10GB–14GB VRAM in float16 precision.
  * **License Requirement**: Non-commercial and Share-Alike constraints (`CC-BY-NC-SA 4.0`).

---

## 4. Speech Synthesis & Voice Cloning

### Kokoro-82M
Kokoro is an ultra-lightweight (82 million parameters) open-weight text-to-speech model providing natural, expression-rich speech synthesis at real-time speeds on standard CPUs and low-end GPUs.

* **Primary Links**:
  * GitHub: [hexgrad/kokoro](https://github.com/hexgrad/kokoro)
  * Hugging Face Model: [hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
* **Licensing**:
  * Code & Weights: `Apache-2.0` (Fully commercial-friendly).
* **Setup & Usage**:

```python
from kokoro import KPipeline
import soundfile as sf

# Initialize pipeline ('a' for American English, 'b' for British English)
pipeline = KPipeline(lang_code="a")

text = "Welcome to Intent Forge. Kokoro synthesizes natural speech locally in real time."
generator = pipeline(text, voice="af_heart", speed=1.0)

for i, (graphemes, phonemes, audio) in enumerate(generator):
  # Output sampling rate is 24000 Hz
  sf.write(f"kokoro_chunk_{i}.wav", audio, 24000)
```

* **Checks & Limitations**:
  * **Resource Requirements**: Model weights are ~300MB. Runs efficiently on CPU or GPU (<2GB VRAM).
  * **Audio Format**: 24kHz mono PCM output.
  * **Multi-Speaker**: Ships with built-in voice presets (`af_heart`, `af_bella`, `am_adam`, `bf_emma`, etc.). Custom voice cloning requires fine-tuning or embedding blending.

---

### Hugging Face Parler-TTS
Parler-TTS is a fully open-source text-to-speech architecture controllable via natural language descriptions (pitch, speaker gender, noise level, speaking pace, and room acoustics).

* **Primary Links**:
  * GitHub: [huggingface/parler-tts](https://github.com/huggingface/parler-tts)
  * Hugging Face Models: [parler-tts/parler-tts-mini-v1](https://huggingface.co/parler-tts/parler-tts-mini-v1), [parler-tts/parler-tts-large-v1](https://huggingface.co/parler-tts/parler-tts-large-v1)
* **Licensing**:
  * Code & Weights: `Apache-2.0`
* **Setup & Usage**:

```python
import soundfile as sf
import torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer

device = "cuda:0" if torch.cuda.is_available() else "cpu"

model = ParlerTTSForConditionalGeneration.from_pretrained(
    "parler-tts/parler-tts-mini-v1"
).to(device)
tokenizer = AutoTokenizer.from_pretrained("parler-tts/parler-tts-mini-v1")

prompt = "The Model Context Protocol connects language models to specialized audio tools."
description = "A male speaker delivers a clear, articulate technical explanation in a studio setting with a steady pace and no background noise."

input_ids = tokenizer(description, return_tensors="pt").input_ids.to(device)
prompt_input_ids = tokenizer(prompt, return_tensors="pt").input_ids.to(device)

generation = model.generate(
    input_ids=input_ids, prompt_input_ids=prompt_input_ids
)
audio_arr = generation.cpu().numpy().squeeze()

sf.write("parler_speech.wav", audio_arr, model.config.sampling_rate)  # 44100 Hz
```

* **Checks & Limitations**:
  * **Controllability**: Speech style is driven entirely by the description prompt. Description wording drastically alters output timbre and quality.
  * **Sample Rate**: High fidelity 44.1kHz mono audio output.

---

### Coqui XTTS v2 (Zero-Shot Voice Cloning)
XTTS v2 is a multi-lingual text-to-speech model capable of cloning voices from a short 3-second reference audio sample across 17+ languages.

* **Primary Links**:
  * GitHub: [coqui-ai/TTS](https://github.com/coqui-ai/TTS)
  * Hugging Face Model: [coqui/XTTS-v2](https://huggingface.co/coqui/XTTS-v2)
* **Licensing**:
  * `CPML` (Coqui Public Model License - Non-Commercial). Commercial license required for business applications.
* **Setup & Usage**:

```python
from TTS.api import TTS

tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2").to(
    "cuda"
)

tts.tts_to_file(
    text="Zero-shot voice cloning reproduces voice timbre directly from a brief reference clip.",
    speaker_wav="reference_voice_3s.wav",  # Clean 3-10 second sample
    language="en",
    file_path="xtts_cloned_output.wav",
)
```

* **Checks & Limitations**:
  * **Reference Quality**: Reference audio must be noise-free, single-speaker 16kHz+ WAV for clear timbre extraction.
  * **Licensing**: CPML explicitly prohibits commercial deployment without a paid enterprise grant.

---

### Suno Bark
Bark is a Transformer-based audio generation model that synthesizes speech, laughter, sighs, background noise, and musical cadence.

* **Primary Links**:
  * GitHub: [suno-ai/bark](https://github.com/suno-ai/bark)
  * Hugging Face Model: [suno/bark](https://huggingface.co/suno/bark)
* **Licensing**:
  * `MIT` (Commercial friendly).
* **Setup & Usage**:

```python
import soundfile as sf
import torch
from transformers import AutoProcessor, BarkModel

processor = AutoProcessor.from_pretrained("suno/bark")
model = BarkModel.from_pretrained(
    "suno/bark", torch_dtype=torch.float16
).to("cuda")

inputs = processor(
    text="[sighs] We have finally unified music, SFX, and speech pipelines! [laughs]",
    voice_preset="v2/en_speaker_6",
).to("cuda")

speech_output = model.generate(**inputs)
sf.write(
    "bark_output.wav",
    speech_output[0].cpu().numpy(),
    model.generation_config.sample_rate,
)  # 24000 Hz
```

* **Checks & Limitations**:
  * **Generative Hallucinations**: Non-deterministic GPT architecture can occasionally hallucinate words or background artifacts.
  * **VRAM Requirements**: ~12GB VRAM for full model in FP32; ~8GB in FP16/quantized.

---

## 5. Stem Separation, Mixing & Processing

### Meta Demucs (HTDemucs v4)
Demucs (Hybrid Transformer Demucs) is the state-of-the-art music source separation system, isolating audio tracks into 4 stems: Drums, Bass, Vocals, and Other.

* **Primary Links**:
  * GitHub: [facebookresearch/audiocraft](https://github.com/facebookresearch/demucs)
* **Licensing**:
  * `MIT`
* **Setup & Usage**:

**CLI Execution**:
```bash
# Extract 4 stems (drums, bass, vocals, other) using fine-tuned Hybrid Transformer
demucs -n htdemucs_ft input_song.mp3 -o output_stems/

# Isolate vocals only (two-stem mode)
demucs -n htdemucs_ft --two-stems=vocals input_song.mp3 -o output_stems/
```

**Python API Integration**:
```python
import torchaudio
from demucs.api import Separator

# Initialize Hybrid Transformer separator
separator = Separator(model="htdemucs_ft", shifts=1, overlap=0.25)
origin, stems = separator.separate_audio_file("input_track.mp3")

# 'stems' is a dictionary: {'drums': Tensor, 'bass': Tensor, 'other': Tensor, 'vocals': Tensor}
for stem_name, stem_tensor in stems.items():
  # Waveform shape: (channels, samples) at 44100 Hz
  torchaudio.save(f"{stem_name}.wav", stem_tensor, separator.samplerate)
```

* **Checks & Limitations**:
  * **Memory Footprint**: ~2GB VRAM per process pass. CPU fallback supported but ~5x slower.
  * **Audio Quality**: HTDemucs v4 significantly outperforms legacy Spleeter in vocal bleed reduction and phase consistency.

---

### Deezer Spleeter
Spleeter is a fast, lightweight audio source separation library written in TensorFlow.

* **Primary Links**:
  * GitHub: [deezer/spleeter](https://github.com/deezer/spleeter)
* **Licensing**:
  * `MIT`
* **Setup & Usage**:

```bash
# Separate into 2 stems (vocals.wav and accompaniment.wav)
spleeter separate -p spleeter:2stems -o output_stems/ input_song.mp3

# Separate into 5 stems (vocals, drums, bass, piano, other)
spleeter separate -p spleeter:5stems -o output_stems/ input_song.mp3
```

* **Checks & Limitations**:
  * **Legacy Architecture**: CNN-based separation exhibits more high-frequency phase artifacts than Demucs HTDemucs.
  * **Sample Rate**: Native 44.1kHz processing.

---

### TorchAudio Processing Utilities
Official PyTorch library for GPU-accelerated audio filtering, resampling, and spectral manipulation.

* **Primary Links**:
  * GitHub: [pytorch/audio](https://github.com/pytorch/audio)
* **Licensing**:
  * `BSD-2-Clause`
* **Setup & Usage**:

```python
import torch
import torchaudio
import torchaudio.transforms as T

# Load audio waveform
waveform, sample_rate = torchaudio.load("raw_recording.wav")

# 1. Resample from 16kHz to 44.1kHz
if sample_rate != 44100:
  resampler = T.Resample(orig_freq=sample_rate, new_freq=44100)
  waveform = resampler(waveform)
  sample_rate = 44100

# 2. Peak Normalization to -1.0 dB
max_val = torch.max(torch.abs(waveform))
if max_val > 0:
  waveform = waveform / max_val * 0.891  # -1.0 dBFS scaling

# 3. Stereo Mixdown / Channel matching
if waveform.shape[0] == 1:
  waveform = waveform.repeat(2, 1)  # Expand Mono to Stereo

torchaudio.save("normalized_processed.wav", waveform, sample_rate)
```

---

## 6. Model Context Protocol (MCP) Audio Integration

Model Context Protocol (MCP) allows AI agents and clients (e.g. Claude Code, Claude Desktop, Cursor) to discover, invoke, and chain audio generation and processing tools via structured RPC tools.

```
+-------------------+        MCP JSON-RPC         +-------------------------+
|   Agent Client    | <-------------------------> | Hugging Face MCP Server |
| (Claude Code/Desk)|                             |   (mcp.huggingface.co)  |
+-------------------+                             +-------------------------+
          |                                                    |
          | Local Tool Execution                               | Remote Inference
          v                                                    v
+-------------------+                             +-------------------------+
|  Kokoro TTS MCP   |                             | Hugging Face Audio Space|
| (Local Python Tool|                             | (MusicGen / AudioLDM2)  |
+-------------------+                             +-------------------------+
```

### 1. Official Hugging Face MCP Server
Hugging Face provides an official MCP server enabling AI agents to search models, inspect audio datasets, and directly execute Hugging Face Audio Spaces (MusicGen, Kokoro, Parler-TTS).

* **Server Endpoint**: `https://huggingface.co/mcp`
* **Configuration** (`claude_desktop_config.json` / Agent Settings):

```json
{
  "mcpServers": {
    "huggingface": {
      "command": "npx",
      "args": [
        "-y",
        "@huggingface/mcp-server"
      ],
      "env": {
        "HF_TOKEN": "hf_your_access_token_here"
      }
    }
  }
}
```

---

### 2. Local Kokoro TTS MCP Server (`aparsoft/kokoro-mcp-server`)
A dedicated MCP server wrapping `Kokoro-82M` for zero-latency local speech synthesis within agent workflows.

* **Primary Link**: [aparsoft/kokoro-mcp-server](https://github.com/aparsoft/kokoro-mcp-server)
* **Configuration**:

```json
{
  "mcpServers": {
    "kokoro-tts": {
      "command": "python",
      "args": [
        "-m",
        "kokoro_mcp_server"
      ],
      "env": {
        "KOKORO_VOICE": "af_heart",
        "KOKORO_SPEED": "1.0"
      }
    }
  }
}
```

* **MCP Tool Exposure**:
  * `generate_speech(text: string, voice?: string, speed?: float) -> { audio_path: string, duration_s: float }`

---

### 3. Gradio Spaces MCP Bridge (`mcp-hfspace`)
Exposes any public or private Hugging Face Audio Space (e.g., `multimodalart/MusicGen`) as an MCP tool definition for agent interaction.

* **Primary Link**: [evalstate/mcp-hfspace](https://github.com/evalstate/mcp-hfspace)
* **Configuration**:

```json
{
  "mcpServers": {
    "hf-audio-spaces": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-hfspace",
        "--spaces",
        "multimodalart/MusicGen,hexgrad/Kokoro-82M"
      ]
    }
  }
}
```

---

## 7. Production Checks & Pipeline Validation

### Audio Technical Checklist
1. **Sample Rate Standardization**:
   * Speech Models (Kokoro: 24kHz, Bark: 24kHz, Parler: 44.1kHz).
   * Music Models (MusicGen: 32kHz, Stable Audio: 44.1kHz).
   * Stem Separators (Demucs: 44.1kHz).
   * **Rule**: Always convert all sub-assets to a common master sampling rate (e.g., 44.1kHz or 48kHz) using `torchaudio.transforms.Resample` before final track mixing.
2. **Loudness Normalization**:
   * Speech target: **-16 LUFS** (or peak -1.0 dBFS).
   * Music target: **-14 LUFS** integrated loudness for streaming standards.
3. **Commercial Compliance Audit**:
   * Commercial Friendly (`Apache-2.0`, `MIT`, `BSD`): Kokoro-82M, Parler-TTS, Suno Bark, Demucs, Spleeter, Stable Audio Open (<$1M revenue).
   * Non-Commercial Only (`CC-BY-NC 4.0`, `CC-BY-NC-SA 4.0`, `CPML`): MusicGen weights, AudioGen weights, AudioLDM2 weights, Coqui XTTS v2.
4. **VRAM Budgeting**:
   * Minimum GPU for single-model inference: 8GB VRAM (`small`/`mini` models).
   * Recommended GPU for multi-model audio pipelines (MusicGen + Parler-TTS + Demucs): 16GB–24GB VRAM (e.g., RTX 4090 / A10G).
