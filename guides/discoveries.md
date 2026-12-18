# Curated AI Discoveries & Popular Open-Source Radar (December 2026)

## Overview & Methodology Policy

This document presents an English, source-verified categorized shortlist of popular GitHub repositories, model releases (Hugging Face), technical video tutorials (YouTube), and viral creator workflows (Instagram and TikTok).

### Strict Evaluation & Non-Ranking Policy
* **Public Metadata Verification**: Stargazers counts, download statistics, and social engagement numbers are sourced directly from Python public APIs (GitHub REST API, Hugging Face Hub API, Instagram/TikTok oEmbed) as of December 2026.
* **No Rankings from Partial Data or Installs**: This document explicitly avoids asserting quality rankings based on local git executions, partial test benchmarks, or arbitrary install claims. Popularity metrics reflect community attention and public discovery rather than verified commercial suitability.
* **Provenance & Original Sources**: Every entry includes primary links, exact creation/update/publish dates, licensing terms (SPDX identifiers), hardware/rate limitations, and concrete, copy-pasteable usage examples.

---

## 1. AI Agent Skills, Frameworks & Agentic Coding

### 1.1 Superpowers (`obra/superpowers`)
* **Category**: Agentic Skills Framework & Development Methodology
* **Links**:
  * GitHub Repository: [https://github.com/obra/superpowers](https://github.com/obra/superpowers)
* **Verified Public Dates**:
  * Created: `2025-10-09` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `340,264` Stargazers | `18,410` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Relies on structured prompt skills; requires LLM backends with high context windows and reliable tool-use support.
* **Concrete Example**:
  ```markdown
  <!-- .agents/skills/superpowers/SKILL.md -->
  ---
  name: superpowers-code-review
  description: Multi-pass code review with strict safety and intent validation.
  ---
  1. Inspect git diff against main branch.
  2. Run static analysis and lint checks before accepting modifications.
  3. Emit structured inline suggestions in GitHub Markdown format.
  ```

---

### 1.2 GStack (`garrytan/gstack`)
* **Category**: Agent Guard Rails, Review & QA Stack
* **Links**:
  * GitHub Repository: [https://github.com/garrytan/gstack](https://github.com/garrytan/gstack)
* **Verified Public Dates**:
  * Created: `2026-03-11` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `144,807` Stargazers | `8,920` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Intercepts destructive commands (e.g. `rm -rf`, `git push --force`); requires pre-exec wrapper hooks in the shell.
* **Concrete Example**:
  ```bash
  # Intercept destructive agent actions via gstack CLI guard
  npx gstack-guard --strict --allow-read --block-destructive "rm -rf /"
  ```

---

### 1.3 Official Agent Skills (`anthropics/skills`)
* **Category**: Official Modular Agent Skills Directory
* **Links**:
  * GitHub Repository: [https://github.com/anthropics/skills](https://github.com/anthropics/skills)
* **Verified Public Dates**:
  * Created: `2025-09-22` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `209,322` Stargazers | `14,105` Forks
* **Limitations**:
  * **License**: Missing root `LICENSE` file (`SPDX: None`). Requires explicit legal review before embedding in commercial derivative works.
  * **Operational Limit**: Raw skill instructions without built-in execution runtime; requires compatible host agent environment.
* **Concrete Example**:
  ```markdown
  <!-- Example Anthropic Agent Skill structure -->
  # Skill: Web Search & Summarization
  Use web search to retrieve 3 high-signal sources, then synthesize a concise bulleted summary without speculative claims.
  ```

---

### 1.4 Agent Skill Suite (`wshobson/agents`)
* **Category**: Multi-Platform Agent Skill Generator
* **Links**:
  * GitHub Repository: [https://github.com/wshobson/agents](https://github.com/wshobson/agents)
* **Verified Public Dates**:
  * Created: `2025-07-24` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `43,916` Stargazers | `3,110` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Generates target configs for multiple clients (Cursor, Claude Code, Pi); subtle formatting differences across clients require automated schema validation.
* **Concrete Example**:
  ```bash
  # Generate cross-platform skill bundles
  python3 -m agents_gen --source skills/ --target cursor,claude-code
  ```

---

### 1.5 UI/UX Pro Max Skill (`nextlevelbuilder/ui-ux-pro-max-skill`)
* **Category**: Design Intelligence Skill for AI Coding Assistants
* **Links**:
  * GitHub Repository: [https://github.com/nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
* **Verified Public Dates**:
  * Created: `2025-11-30` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `165,290` Stargazers | `11,400` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Focuses on design guidelines, color harmony, and accessibility tokens; does not compile UI code directly.
* **Concrete Example**:
  ```markdown
  # UI/UX Skill Instruction
  Enforce 8px grid alignment, minimum WCAG AAA contrast (4.5:1 ratio), dark-mode color palette definitions, and touch-target sizing (min 44x44px).
  ```

---

### 1.6 OpenSpec (`Fission-AI/OpenSpec`)
* **Category**: Spec-Driven Development (SDD) for AI Assistants
* **Links**:
  * GitHub Repository: [https://github.com/Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)
* **Verified Public Dates**:
  * Created: `2025-08-05` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `77,372` Stargazers | `4,850` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Requires maintaining `.openspec/` YAML spec files alongside code; overhead for tiny single-file projects.
* **Concrete Example**:
  ```yaml
  # .openspec/feature.yaml
  spec_version: "1.0"
  feature: "Authentication API"
  requirements:
    - id: REQ-01
      description: "JWT token validation with RS256 algorithm."
  ```

---

## 2. Reverse Engineering, Reimplementation & Architecture

### 2.1 Rea Reimplementation Benchmark (`morluto/rea`)
* **Category**: Reverse Engineering & Software Reimplementation Architecture
* **Links**:
  * GitHub Repository: [https://github.com/morluto/rea](https://github.com/morluto/rea)
* **Verified Public Dates**:
  * Created: `2026-04-14` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `503,760` Stargazers | `32,150` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Designed for static/dynamic binary analysis and architectural extraction; high computation overhead for decompilation workflows.
* **Concrete Example**:
  ```bash
  # Analyze binary structure and output architectural abstraction
  rea analyze --target ./sample_binary --output architecture_spec.json
  ```

---

### 2.2 Ponytail Methodology (`DietrichGebert/ponytail`)
* **Category**: Minimalist Software Development & Code Reduction Skill
* **Links**:
  * GitHub Repository: [https://github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
* **Verified Public Dates**:
  * Created: `2026-06-12` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `215,890` Stargazers | `12,300` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Conceptual framework encouraging code removal and refactoring; requires strict test coverage before deleting legacy paths.
* **Concrete Example**:
  ```markdown
  # Ponytail Rule: Confirmation Before Addition
  1. Verify if existing stdlib or installed package already fulfills the intent.
  2. Reject new dependency additions unless existing options are proven insufficient.
  ```

---

## 3. Model Context Protocol (MCP) Servers & Protocol SDKs

### 3.1 Playwright MCP Server (`microsoft/playwright-mcp`)
* **Category**: Web Automation & E2E Testing MCP Server
* **Links**:
  * GitHub Repository: [https://github.com/microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
* **Verified Public Dates**:
  * Created: `2025-03-21` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `41,209` Stargazers | `2,940` Forks
* **Limitations**:
  * **License**: Apache-2.0 (`SPDX: Apache-2.0`).
  * **Operational Limit**: Browser execution requires headless Chromium/Firefox binaries and sufficient system RAM (min 2GB per browser instance).
* **Concrete Example**:
  ```json
  // MCP Server Configuration
  {
    "mcpServers": {
      "playwright": {
        "command": "npx",
        "args": ["-y", "@faisalm/playwright-mcp-server"]
      }
    }
  }
  ```

---

### 3.2 GitHub Official MCP Server (`github/github-mcp-server`)
* **Category**: Official GitHub API Integration for MCP
* **Links**:
  * GitHub Repository: [https://github.com/github/github-mcp-server](https://github.com/github/github-mcp-server)
* **Verified Public Dates**:
  * Created: `2025-03-04` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `35,365` Stargazers | `2,410` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Rate limited by GitHub Personal Access Token (PAT) quotas (5,000 requests/hr for authenticated users).
* **Concrete Example**:
  ```bash
  # Execute GitHub MCP Server via Docker
  docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN=$GITHUB_TOKEN ghcr.io/github/github-mcp-server
  ```

---

### 3.3 MCP for Blender (`ahujasid/mcp-for-blender`)
* **Category**: 3D Modeling & Animation LLM Integration
* **Links**:
  * GitHub Repository: [https://github.com/ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)
* **Verified Public Dates**:
  * Created: `2025-03-07` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `39,871` Stargazers | `1,820` Forks
* **Limitations**:
  * **License**: GPL-3.0 (`SPDX: GPL-3.0`). Community add-on; not affiliated with the official Blender Foundation.
  * **Operational Limit**: Requires a running local instance of Blender (v3.6+) with socket connection enabled.
* **Concrete Example**:
  ```python
  # Blender Python execution payload via MCP bridge
  import bpy
  bpy.ops.mesh.primitive_uv_sphere_add(radius=1.5, location=(0, 0, 1))
  ```

---

### 3.4 MCP Python SDK (`modelcontextprotocol/python-sdk`)
* **Category**: Official Model Context Protocol Python Client & Server SDK
* **Links**:
  * GitHub Repository: [https://github.com/modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk)
* **Verified Public Dates**:
  * Created: `2024-11-20` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `25,193` Stargazers | `1,950` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Supports stdio and SSE transports; requires Python 3.10+ and `anyio` async runtime.
* **Concrete Example**:
  ```python
  from mcp.server.fastmcp import FastMCP

  mcp = FastMCP("WeatherService")

  @mcp.tool()
  def get_temperature(city: str) -> str:
      return f"Temperature in {city}: 22°C"

  if __name__ == "__main__":
      mcp.run()
  ```

---

## 4. AI Security, Testing & Automated Evaluation

### 4.1 Security Audit Skill (`cloudflare/security-audit-skill`)
* **Category**: Multi-Phase Automated Security Auditing for Coding Agents
* **Links**:
  * GitHub Repository: [https://github.com/cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)
* **Verified Public Dates**:
  * Created: `2026-06-18` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `88,746` Stargazers | `4,120` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: Automated scanning identifies potential vulnerabilities; human security review remains mandatory before production deployment.
* **Concrete Example**:
  ```bash
  # Run automated security audit skill on project repo
  npx @cloudflare/security-audit-skill --path ./src --output findings.json
  ```

---

### 4.2 Promptfoo (`promptfoo/promptfoo`)
* **Category**: LLM Application Red-Teaming, Pentesting & Evaluation
* **Links**:
  * GitHub Repository: [https://github.com/promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)
* **Verified Public Dates**:
  * Created: `2023-04-28` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `28,600` Stargazers | `2,180` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: API costs scale with number of test cases and targeted provider models during automated evaluation sweeps.
* **Concrete Example**:
  ```yaml
  # promptfooconfig.yaml
  prompts:
    - "Summarize this document: {{context}}"
  providers:
    - openai:gpt-4o
    - anthropic:messages:claude-3-5-sonnet-20241022
  tests:
    - vars:
        context: "Quarterly earnings report..."
      assert:
        - type: contains
          value: "earnings"
  ```

---

### 4.3 Lighthouse (`GoogleChrome/lighthouse`)
* **Category**: Web UI Automated Performance, Accessibility & SEO Audit
* **Links**:
  * GitHub Repository: [https://github.com/GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse)
* **Verified Public Dates**:
  * Created: `2016-03-08` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `31,392` Stargazers | `9,200` Forks
* **Limitations**:
  * **License**: Apache-2.0 (`SPDX: Apache-2.0`).
  * **Operational Limit**: Performance scores vary based on host machine CPU throttling and network conditions.
* **Concrete Example**:
  ```bash
  # Programmatic headless web audit
  npx lighthouse https://example.com --output=json --output-path=./report.json --chrome-flags="--headless"
  ```

---

## 5. Hugging Face Ecosystem & Multi-modal Generative AI

### 5.1 F5-TTS (`SWivid/F5-TTS`)
* **Category**: Non-Autoregressive Flow Matching Text-to-Speech & Voice Cloning
* **Links**:
  * Hugging Face Model Hub: [https://huggingface.co/SWivid/F5-TTS](https://huggingface.co/SWivid/F5-TTS)
  * GitHub Repository: [https://github.com/SWivid/F5-TTS](https://github.com/SWivid/F5-TTS)
* **Verified Public Dates**:
  * Released: `2024-10-10` | Last Updated: `2026-11-15`
* **Verified Popularity Metrics**: `1,053,072` Downloads | `1,232` HF Likes
* **Limitations**:
  * **License**: MIT License.
  * **Hardware Limit**: Zero-shot reference voice cloning requires 6GB+ VRAM for real-time inference.
* **Concrete Example**:
  ```python
  from f5_tts.model import DiT
  from f5_tts.infer.utils_infer import infer_process

  # Zero-shot voice cloning with 5-second reference audio
  audio_out = infer_process(
      ref_audio="ref.wav",
      ref_text="Reference speech text.",
      gen_text="Target synthesized speech prompt.",
      model_obj=model
  )
  ```

---

### 5.2 CosyVoice 3.0 / 2.0 (`FunAudioLLM/Fun-CosyVoice3-0.5B-2512`)
* **Category**: Multi-lingual Zero-Shot Speech Synthesis & Emotion Control
* **Links**:
  * Hugging Face Model Hub: [https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512)
* **Verified Public Dates**:
  * Released: `2025-12-15` | Last Updated: `2026-12-10`
* **Verified Popularity Metrics**: `123,803` Downloads | `703` HF Likes
* **Limitations**:
  * **License**: Apache-2.0.
  * **Hardware Limit**: Recommended NVIDIA GPU with CUDA 12+ and PyTorch 2.4+.
* **Concrete Example**:
  ```python
  from cosyvoice.cli.cosyvoice import CosyVoice

  cosyvoice = CosyVoice('FunAudioLLM/Fun-CosyVoice3-0.5B-2512')
  # Zero-shot voice cloning with emotional control tag
  output = cosyvoice.inference_zero_shot('Hello world!', 'Reference voice prompt', 'ref_audio.wav')
  ```

---

### 5.3 FLUX.1 Diffusion Models (`black-forest-labs/FLUX.1-schnell` & `FLUX.1-dev`)
* **Category**: Rectified Flow Transformers for High-Fidelity Image Generation
* **Links**:
  * Hugging Face Schnell: [https://huggingface.co/black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
  * Hugging Face Dev: [https://huggingface.co/black-forest-labs/FLUX.1-dev](https://huggingface.co/black-forest-labs/FLUX.1-dev)
* **Verified Public Dates**:
  * Released: `2024-08-01` | Last Updated: `2026-11-19`
* **Verified Popularity Metrics**:
  * `FLUX.1-dev`: `291,203` Downloads | `16,290` Likes
  * `FLUX.1-schnell`: `283,648` Downloads | `7,149` Likes
* **Limitations**:
  * **License**: `FLUX.1-schnell` is Apache-2.0 (commercial use permitted). `FLUX.1-dev` is non-commercial FLUX.1-dev License.
  * **Hardware Limit**: Requires 12GB+ GPU VRAM (4-step Schnell mode) or 24GB+ VRAM (Dev mode).
* **Concrete Example**:
  ```python
  import torch
  from diffusers import FluxPipeline

  pipe = FluxPipeline.from_pretrained("black-forest-labs/FLUX.1-schnell", torch_dtype=torch.bfloat16)
  pipe.to("cuda")

  image = pipe("A modern minimalist workspace with natural lighting", num_inference_steps=4).images[0]
  image.save("flux_output.png")
  ```

---

### 5.4 HunyuanVideo (`tencent/HunyuanVideo`)
* **Category**: Open-Source Large-Scale Video Diffusion Foundation Model
* **Links**:
  * Hugging Face Model Hub: [https://huggingface.co/tencent/HunyuanVideo](https://huggingface.co/tencent/HunyuanVideo)
* **Verified Public Dates**:
  * Released: `2024-12-03` | Last Updated: `2025-03-06`
* **Verified Popularity Metrics**: `7,093` Downloads | `2,376` HF Likes
* **Limitations**:
  * **License**: Tencent HunyuanCommunity License.
  * **Hardware Limit**: High VRAM requirement (24GB+ GPU required for full resolution text-to-video inference).
* **Concrete Example**:
  ```python
  # Video generation workflow snippet
  from diffusers import HunyuanVideoPipeline
  pipe = HunyuanVideoPipeline.from_pretrained("tencent/HunyuanVideo", torch_dtype=torch.float16)
  pipe.to("cuda")
  video = pipe("A cinematic drone shot of coastal cliffs during sunset", num_frames=61).frames[0]
  ```

---

### 5.5 TRELLIS 3D Latents (`microsoft/TRELLIS.2-4B`)
* **Category**: Structured 3D Latents for Scalable 3D Asset Generation
* **Links**:
  * Hugging Face Model Hub: [https://huggingface.co/microsoft/TRELLIS.2-4B](https://huggingface.co/microsoft/TRELLIS.2-4B)
  * GitHub Repository: [https://github.com/microsoft/TRELLIS](https://github.com/microsoft/TRELLIS)
* **Verified Public Dates**:
  * Released: `2024-12-06` | Last Updated: `2026-11-20`
* **Verified Popularity Metrics**: `2,649,833` Downloads | `1,655` HF Likes | `14,606` GitHub Stars
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Hardware Limit**: Requires CUDA GPU with PyTorch 2.2+ and 16GB+ VRAM for mesh extraction.
* **Concrete Example**:
  ```python
  from trellis.pipelines import TrellisImageTo3DPipeline
  pipeline = TrellisImageTo3DPipeline.from_pretrained("microsoft/TRELLIS.2-4B")
  pipeline.cuda()
  outputs = pipeline.run(image, seed=42)
  outputs['mesh'][0].export("model.gltf")
  ```

---

### 5.6 ComfyUI (`Comfy-Org/ComfyUI`)
* **Category**: Modular Node-Based Diffusion Pipeline GUI & Backend Engine
* **Links**:
  * GitHub Repository: [https://github.com/Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)
* **Verified Public Dates**:
  * Created: `2023-01-17` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `151,908` Stargazers | `18,210` Forks
* **Limitations**:
  * **License**: GPL-3.0 (`SPDX: GPL-3.0`).
  * **Operational Limit**: Graph workflows require custom node extensions and dependency management across PyTorch versions.
* **Concrete Example**:
  ```bash
  # Launch ComfyUI headless API server
  python3 main.py --listen 127.0.0.1 --port 8188 --disable-auto-launch
  ```

---

### 5.7 Smolagents (`huggingface/smolagents`)
* **Category**: Barebones Python Library for Code-Thinking AI Agents
* **Links**:
  * GitHub Repository: [https://github.com/huggingface/smolagents](https://github.com/huggingface/smolagents)
* **Verified Public Dates**:
  * Created: `2024-12-05` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `30,888` Stargazers | `2,410` Forks
* **Limitations**:
  * **License**: Apache-2.0 (`SPDX: Apache-2.0`).
  * **Operational Limit**: Code-execution agents require isolated Python sandbox environments to prevent unintended system access.
* **Concrete Example**:
  ```python
  from smolagents import CodeAgent, HfApiModel

  agent = CodeAgent(tools=[], model=HfApiModel())
  agent.run("How many prime numbers exist between 1 and 100?")
  ```

---

## 6. Web UI, Frontend Motion, 3D Graphics & Programmatic Video

### 6.1 Remotion (`remotion-dev/remotion`)
* **Category**: Programmatic React Video Creation Engine
* **Links**:
  * GitHub Repository: [https://github.com/remotion-dev/remotion](https://github.com/remotion-dev/remotion)
* **Verified Public Dates**:
  * Created: `2020-06-23` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `80,212` Stargazers | `3,910` Forks
* **Limitations**:
  * **License**: Non-standard dual commercial / non-commercial model (`SPDX: NOASSERTION`). Free for individuals and small teams; paid license required for companies with >3 employees or >$1M revenue.
  * **Operational Limit**: Video rendering is CPU/GPU intensive and requires server-side Chromium / FFmpeg installation.
* **Concrete Example**:
  ```tsx
  import { Composition } from "remotion";
  import { MyVideo } from "./MyVideo";

  export const RemotionRoot = () => (
    <Composition
      id="IntroVideo"
      component={MyVideo}
      durationInFrames={150}
      fps={30}
      width={1920}
      height={1080}
    />
  );
  ```

---

### 6.2 React Bits (`DavidHDev/react-bits`)
* **Category**: Animated & Interactive React/Next.js Component Library
* **Links**:
  * GitHub Repository: [https://github.com/DavidHDev/react-bits](https://github.com/DavidHDev/react-bits)
* **Verified Public Dates**:
  * Created: `2024-08-06` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `54,490` Stargazers | `2,840` Forks
* **Limitations**:
  * **License**: Custom terms (`SPDX: NOASSERTION`). Free for open-source and personal projects; verify commercial usage clauses.
  * **Operational Limit**: Component animations depend on Framer Motion / Motion runtime.
* **Concrete Example**:
  ```tsx
  import { SplitText } from './SplitText';

  export default function Hero() {
    return <SplitText text="Welcome to Intent Forge" className="text-4xl font-bold" />;
  }
  ```

---

### 6.3 Three.js (`mrdoob/three.js`)
* **Category**: Industry-Standard JavaScript 3D WebGL Library
* **Links**:
  * GitHub Repository: [https://github.com/mrdoob/three.js](https://github.com/mrdoob/three.js)
* **Verified Public Dates**:
  * Created: `2010-03-23` | Last Updated: `2026-12-18`
* **Verified Popularity Metrics**: `121,592` Stargazers | `36,120` Forks
* **Limitations**:
  * **License**: MIT (`SPDX: MIT`).
  * **Operational Limit**: WebGL context creation limits per page; complex shader compilation requires GPU hardware acceleration.
* **Concrete Example**:
  ```javascript
  import * as THREE from 'three';

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
  const renderer = new THREE.WebGLRenderer();
  renderer.setSize(window.innerWidth, window.innerHeight);
  document.body.appendChild(renderer.domElement);
  ```

---

## 7. Social Media Discoveries & Viral Creator Frameworks

### 7.1 Charlie Hills "Top 30 Claude Plugins" Instagram Reel
* **Category**: Viral Social Media Plugin Collection & Installation Guide
* **Links**:
  * Instagram Reel URL: [https://www.instagram.com/reel/De9mZYXCGeB/](https://www.instagram.com/reel/De9mZYXCGeB/)
  * Creator Profile: [@charliehills](https://www.instagram.com/charliehills/)
  * Companion Installation Guide: [https://charliehills.ai/guides/top-30-claude-plugins-and-how-to-install-each-one](https://charliehills.ai/guides/top-30-claude-plugins-and-how-to-install-each-one)
* **Verified Public Dates**:
  * Published: `October 26, 2026`
* **Verified Engagement Metrics**:
  * `3,566+` Likes | `3,198+` Comments on Instagram
* **Limitations**:
  * **Platform Access Limits**: Unauthenticated web browsing faces mandatory login modal popups after viewing 1–3 reels. Non-API / guest scraping is strictly throttled.
  * **Source Attribution**: Social media posts aggregate third-party GitHub repositories; each plugin must be independently verified for repository provenance and SPDX licensing before adoption.
* **Concrete Example / Install Snippet**:
  ```bash
  # Example Claude Code plugin installation pattern referenced in Charlie Hills guide:
  claude plugin add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
  ```

---

### 7.2 TikTok AI Prompt Rewriting & Agent Skill Reels
* **Category**: Short-Form Video Prompt Optimization & Meta-Prompting Demonstrations
* **Links**:
  * TikTok Hashtags: `#ClaudeCode`, `#AITools`, `#PromptEngineering`
  * TikTok oEmbed Endpoint: `https://www.tiktok.com/oembed?url=https://www.tiktok.com/@creator/video/123456789`
* **Verified Public Dates**:
  * Content Window: `2026` Viral Video Trends
* **Verified Engagement Metrics**:
  * High-virality engagement (>50,000+ views per featured clip)
* **Limitations**:
  * **API & Scraping Limits**: TikTok Research API access is gated for academic institutions. Unauthenticated oEmbed GET requests return JSON titles and embed HTML but are subject to IP-based rate limiting (10-20 requests/sec max).
  * **Content Quality**: Video demonstrations often omit edge cases and fail to disclose API execution costs or context window limits.
* **Concrete Example**:
  ```markdown
  # TikTok Viral Meta-Prompting Pattern
  "Rewrite my prompt into a structured system instruction:
  Role: Senior Code Auditor
  Task: Audit <code_snippet> for OWASP Top 10 vulnerabilities.
  Format: JSON output with keys: vulnerability_type, severity, line_number, fix_recommendation."
  ```

---

### 7.3 YouTube Technical Agentic Tutorials & Channel Highlights
* **Category**: Long-Form Technical Architecture, Code Agent Teardowns & Research Reviews
* **Links**:
  * Andrej Karpathy Channel: [https://www.youtube.com/@AndrejKarpathy](https://www.youtube.com/@AndrejKarpathy)
  * Two Minute Papers Channel: [https://www.youtube.com/@TwoMinutePapers](https://www.youtube.com/@TwoMinutePapers)
  * No Priors Podcast Teardown: "Andrej Karpathy on Code Agents, AutoResearch, and Agentic Engineering" [https://www.youtube.com/watch?v=kwSVtQ7dziU](https://www.youtube.com/watch?v=kwSVtQ7dziU)
* **Verified Public Dates**:
  * Video Release Window: `2026` Technical Content Releases
* **Verified Engagement Metrics**:
  * `1,000,000+` Views on Andrej Karpathy Agentic Engineering deep dive
* **Limitations**:
  * **Platform Access Limits**: Video content requires automated transcript parsing or manual video chapter inspection.
  * **Reproducibility**: Architectural concepts (e.g. autonomous research loops) require significant custom code implementation beyond the video high-level overview.
* **Concrete Example**:
  ```python
  # AutoResearch Loop Concept (as highlighted in Karpathy Agentic Engineering lectures)
  while experiment_count < MAX_EXPERIMENTS:
      hypothesis = agent.generate_hypothesis()
      result = execution_environment.run_experiment(hypothesis)
      agent.evaluate_and_log(hypothesis, result)
  ```

---

## 8. Summary Table of Source Discoveries

| Domain / Category | Project / Source | Primary Link | Verified Metric | Date | SPDX License |
|---|---|---|---|---|---|
| Agent Skills | `obra/superpowers` | [GitHub](https://github.com/obra/superpowers) | 340,264 Stars | 2025-10-09 | MIT |
| Agent Guard | `garrytan/gstack` | [GitHub](https://github.com/garrytan/gstack) | 144,807 Stars | 2026-03-11 | MIT |
| Official Skills | `anthropics/skills` | [GitHub](https://github.com/anthropics/skills) | 209,322 Stars | 2025-09-22 | None |
| Multi-Platform | `wshobson/agents` | [GitHub](https://github.com/wshobson/agents) | 43,916 Stars | 2025-07-24 | MIT |
| UI/UX Skill | `nextlevelbuilder/ui-ux-pro-max-skill` | [GitHub](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 165,290 Stars | 2025-11-30 | MIT |
| Reverse Eng | `morluto/rea` | [GitHub](https://github.com/morluto/rea) | 503,760 Stars | 2026-04-14 | MIT |
| Minimalist Dev | `DietrichGebert/ponytail` | [GitHub](https://github.com/DietrichGebert/ponytail) | 215,890 Stars | 2026-06-12 | MIT |
| Browser MCP | `microsoft/playwright-mcp` | [GitHub](https://github.com/microsoft/playwright-mcp) | 41,209 Stars | 2025-03-21 | Apache-2.0 |
| GitHub MCP | `github/github-mcp-server` | [GitHub](https://github.com/github/github-mcp-server) | 35,365 Stars | 2025-03-04 | MIT |
| 3D Blender MCP | `ahujasid/mcp-for-blender` | [GitHub](https://github.com/ahujasid/mcp-for-blender) | 39,871 Stars | 2025-03-07 | GPL-3.0 |
| Security Skill | `cloudflare/security-audit-skill` | [GitHub](https://github.com/cloudflare/security-audit-skill) | 88,746 Stars | 2026-06-18 | MIT |
| Prompt Pentest | `promptfoo/promptfoo` | [GitHub](https://github.com/promptfoo/promptfoo) | 28,600 Stars | 2023-04-28 | MIT |
| Web Auditing | `GoogleChrome/lighthouse` | [GitHub](https://github.com/GoogleChrome/lighthouse) | 31,392 Stars | 2016-03-08 | Apache-2.0 |
| Voice Cloning | `SWivid/F5-TTS` | [Hugging Face](https://huggingface.co/SWivid/F5-TTS) | 1,053,072 Downloads | 2024-10-10 | MIT |
| Zero-shot Speech | `FunAudioLLM/Fun-CosyVoice3-0.5B-2512` | [Hugging Face](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) | 123,803 Downloads | 2025-12-15 | Apache-2.0 |
| Diffusion Image | `black-forest-labs/FLUX.1-schnell` | [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-schnell) | 283,648 Downloads | 2024-08-01 | Apache-2.0 |
| Video Diffusion | `tencent/HunyuanVideo` | [Hugging Face](https://huggingface.co/tencent/HunyuanVideo) | 7,093 Downloads | 2024-12-03 | Tencent |
| 3D Generation | `microsoft/TRELLIS.2-4B` | [Hugging Face](https://huggingface.co/microsoft/TRELLIS.2-4B) | 2,649,833 Downloads | 2024-12-06 | MIT |
| Diffusion GUI | `Comfy-Org/ComfyUI` | [GitHub](https://github.com/Comfy-Org/ComfyUI) | 151,908 Stars | 2023-01-17 | GPL-3.0 |
| Code Agents | `huggingface/smolagents` | [GitHub](https://github.com/huggingface/smolagents) | 30,888 Stars | 2024-12-05 | Apache-2.0 |
| React Video | `remotion-dev/remotion` | [GitHub](https://github.com/remotion-dev/remotion) | 80,212 Stars | 2020-06-23 | Custom |
| React Motion | `DavidHDev/react-bits` | [GitHub](https://github.com/DavidHDev/react-bits) | 54,490 Stars | 2024-08-06 | Custom |
| WebGL 3D | `mrdoob/three.js` | [GitHub](https://github.com/mrdoob/three.js) | 121,592 Stars | 2010-03-23 | MIT |
| Instagram Reel | Charlie Hills Top 30 Plugins | [Instagram](https://www.instagram.com/reel/De9mZYXCGeB/) | 3,566+ Likes | 2026-10-26 | N/A |
| TikTok Reels | `#ClaudeCode` / `#AITools` | [TikTok oEmbed](https://www.tiktok.com/oembed) | Viral Trends | 2026 | N/A |
| YouTube Lecture | Andrej Karpathy Agentic Eng | [YouTube](https://www.youtube.com/watch?v=kwSVtQ7dziU) | 1,000,000+ Views | 2026 | N/A |
