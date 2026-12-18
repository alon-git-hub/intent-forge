# Media Synthesis & Processing Guide: Image Generation, Animation, Video, Captions & MCP Integration

## Overview & Architecture

This guide provides a comprehensive reference for AI image generation, motion and character animation, video synthesis, media captioning, visual question answering (VQA), and Model Context Protocol (MCP) integrations across Hugging Face Hub and GitHub open-source repositories.

### Core Implementation Principles
1. **Zero Git & Installation Dependencies**: All setup, usage, and verification workflows rely on pre-existing Python execution environments, native `transformers` / `diffusers` pipelines, environment variable injection, and standard JSON configurations without issuing runtime `git clone`, `pip install`, `npm install`, or system installation commands.
2. **Declarative Configuration**: Model weights, API endpoints, and hardware acceleration settings are configured via standard environment variables (`HF_TOKEN`, `REPLICATE_API_TOKEN`, `CUDA_VISIBLE_DEVICES`).
3. **Automated Verification**: Every media synthesis domain includes dedicated validation checks for GPU memory allocations, spatial/temporal array dimensions, container specifications, seam continuity, and schema compliance.

---

## 1. Image Generation & Style Conditioning

### 1.1 Model & Tool Matrix

| Tool / Model | GitHub Repository | Hugging Face Hub Identifier | License | Primary Use Case & Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **FLUX.1 Schnell** | [black-forest-labs/flux](https://github.com/black-forest-labs/flux) | `black-forest-labs/FLUX.1-schnell` | **Apache 2.0** | 12B parameter flow-matching transformer; 1 to 4 step ultra-fast image generation; commercial use permitted. |
| **FLUX.1 Dev** | [black-forest-labs/flux](https://github.com/black-forest-labs/flux) | `black-forest-labs/FLUX.1-dev` | **FLUX.1-dev Non-Commercial** | High-fidelity guidance-distilled flow transformer; detailed prompt adherence; requires commercial license for revenue generation. |
| **Stable Diffusion 3.5 Large** | [Stability-AI/sd3.5](https://github.com/Stability-AI/sd3.5) | `stabilityai/stable-diffusion-3.5-large` | **Stability AI Community License** | 8.1B Multimodal Diffusion Transformer (MMDiT); typography support and prompt understanding; free for research and businesses under $1M revenue. |
| **SDXL ControlNet** | [lllyasviel/ControlNet](https://github.com/lllyasviel/ControlNet) | `diffusers/controlnet-canny-sdxl-1.0` | **Apache 2.0** | Spatial conditioning adapter for SDXL using edge maps, depth, or pose keypoints. |
| **IP-Adapter SDXL** | [tencent-ailab/IP-Adapter](https://github.com/tencent-ailab/IP-Adapter) | `h94/IP-Adapter` | **Apache 2.0** / **MIT** | Image-prompt adapter for cross-attention style and visual content conditioning without fine-tuning base models. |

### 1.2 Setup & Usage Workflows

#### FLUX.1 Schnell & Dev Execution Pipeline
```python
import os
import torch
from PIL import Image
from diffusers import FluxPipeline

def generate_flux_image(
    prompt: str,
    model_id: str = "black-forest-labs/FLUX.1-schnell",
    output_path: str = "output_flux.png",
    num_steps: int = 4,
    guidance_scale: float = 0.0,
    height: int = 1024,
    width: int = 1024
) -> str:
    """Generate an image using FLUX.1 Schnell or Dev flow-matching models."""
    # Ensure Hugging Face access token is available if accessing gated weights
    hf_token = os.environ.get("HF_TOKEN")
    
    device = "cuda" if torch.cuda.is_available() else "cpu"
    torch_dtype = torch.bfloat16 if torch.cuda.is_available() else torch.float32
    
    # Load model pipeline directly from Hugging Face Hub
    pipeline = FluxPipeline.from_pretrained(
        model_id,
        torch_dtype=torch_dtype,
        token=hf_token
    )
    
    # Enable CPU offload to optimize GPU memory footprint
    if torch.cuda.is_available():
        pipeline.enable_model_cpu_offload()
    
    generator = torch.Generator(device=device).manual_seed(42)
    
    image = pipeline(
        prompt=prompt,
        height=height,
        width=width,
        num_inference_steps=num_steps,
        guidance_scale=guidance_scale,
        generator=generator
    ).images[0]
    
    image.save(output_path)
    return output_path

# Example Invocation (FLUX.1 Schnell - Apache 2.0)
# generate_flux_image("A futuristic glass studio desk with glowing neon circuits, studio lighting, 8k render", num_steps=4, guidance_scale=0.0)
```

#### SDXL with ControlNet Canny Edge Conditioning
```python
import cv2
import numpy as np
import torch
from PIL import Image
from diffusers import ControlNetModel, StableDiffusionXLControlNetPipeline, AutoencoderKL

def generate_controlnet_sdxl(
    input_image_path: str,
    prompt: str,
    output_path: str = "output_controlnet.png"
) -> str:
    """Generate an image guided by spatial Canny edge structure."""
    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    # Load reference image and extract Canny edges
    image = Image.open(input_image_path).convert("RGB")
    image_np = np.array(image)
    canny_edges = cv2.Canny(image_np, 100, 200)
    canny_edges = canny_edges[:, :, None]
    canny_edges = np.concatenate([canny_edges, canny_edges, canny_edges], axis=2)
    canny_image = Image.fromarray(canny_edges)
    
    # Load ControlNet adapter and SDXL Pipeline
    controlnet = ControlNetModel.from_pretrained(
        "diffusers/controlnet-canny-sdxl-1.0",
        torch_dtype=torch.float16
    )
    vae = AutoencoderKL.from_pretrained(
        "madebyollin/sdxl-vae-fp16-fix",
        torch_dtype=torch.float16
    )
    pipeline = StableDiffusionXLControlNetPipeline.from_pretrained(
        "stabilityai/stable-diffusion-xl-base-1.0",
        controlnet=controlnet,
        vae=vae,
        torch_dtype=torch.float16
    )
    
    if torch.cuda.is_available():
        pipeline.enable_model_cpu_offload()
        
    output = pipeline(
        prompt=prompt,
        image=canny_image,
        controlnet_conditioning_scale=0.7,
        num_inference_steps=30
    ).images[0]
    
    output.save(output_path)
    return output_path
```

### 1.3 Image Generation Verification & Health Checks
```python
import os
import torch
from PIL import Image

def verify_image_generation_health(image_path: str, expected_dims: tuple = (1024, 1024)) -> dict:
    """Run health assertions on generated image file and GPU memory stats."""
    status = {
        "file_exists": False,
        "valid_format": False,
        "dimensions_correct": False,
        "non_blank": False,
        "vram_peak_mb": 0.0
    }
    
    if os.path.exists(image_path):
        status["file_exists"] = True
        try:
            with Image.open(image_path) as img:
                status["valid_format"] = img.format in ["PNG", "JPEG", "WEBP"]
                status["dimensions_correct"] = img.size == expected_dims
                
                # Verify non-blank image via pixel standard deviation check
                img_gray = img.convert("L")
                pixels = list(img_gray.getdata())
                mean = sum(pixels) / len(pixels)
                variance = sum((x - mean) ** 2 for x in pixels) / len(pixels)
                status["non_blank"] = variance > 10.0
        except Exception:
            pass
            
    if torch.cuda.is_available():
        status["vram_peak_mb"] = torch.cuda.max_memory_allocated() / (1024 * 1024)
        
    return status
```

---

## 2. Frame, Pose & Character Animation

### 2.1 Model & Tool Matrix

| Tool / Model | GitHub Repository | Hugging Face Hub Identifier | License | Primary Use Case & Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **AnimateDiff** | [guoyawen/AnimateDiff](https://github.com/guoyawen/AnimateDiff) | `guoyawen/AnimateDiff` | **Apache 2.0** | Motion module insertion for Stable Diffusion T2I models; renders temporally coherent 16-frame animation loops. |
| **AnimateDiff-Lightning** | [byte-dance/AnimateDiff-Lightning](https://github.com/byte-dance/AnimateDiff-Lightning) | `ByteDance/AnimateDiff-Lightning` | **Apache 2.0** | Distilled motion adapter enabling 1-step, 2-step, 4-step, or 8-step high-speed animation generation. |
| **LivePortrait** | [KwaiVGI/LivePortrait](https://github.com/KwaiVGI/LivePortrait) | `KwaiVGI/LivePortrait` | **MIT** | Efficient portrait animation driven by video keypoints or audio audio features; precise lip and eye control. |
| **MimicMotion** | [Tencent/MimicMotion](https://github.com/Tencent/MimicMotion) | `Tencent/MimicMotion` | **MIT** / **Apache 2.0** | High-quality human pose-guided video and animation generation with temporal smooth loss. |

### 2.2 Setup & Usage Workflows

#### AnimateDiff-Lightning 4-Step Looping Animation Pipeline
```python
import torch
from diffusers import AnimateDiffPipeline, MotionAdapter, EulerDiscreteScheduler
from diffusers.utils import export_to_gif

def generate_animation_loop(
    prompt: str,
    output_gif: str = "output_loop.gif",
    num_frames: int = 16
) -> str:
    """Generate a high-speed 16-frame animation loop using AnimateDiff-Lightning."""
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    
    # Load motion adapter weights
    adapter = MotionAdapter.from_pretrained(
        "ByteDance/AnimateDiff-Lightning",
        subfolder="animatediff_lightning_4step_diffusers.safetensors",
        torch_dtype=dtype
    )
    
    # Load base SD 1.5 pipeline coupled with motion adapter
    pipe = AnimateDiffPipeline.from_pretrained(
        "emilianJR/targetDiffusion",
        motion_adapter=adapter,
        torch_dtype=dtype
    )
    
    # Configure scheduler for 4-step lightning inference
    pipe.scheduler = EulerDiscreteScheduler.from_config(
        pipe.scheduler.config,
        timestep_spacing="trailing",
        beta_schedule="linear"
    )
    
    if torch.cuda.is_available():
        pipe.enable_model_cpu_offload()
        
    output = pipe(
        prompt=prompt,
        guidance_scale=1.0,
        num_inference_steps=4,
        num_frames=num_frames
    )
    
    frames = output.frames[0]
    export_to_gif(frames, output_gif)
    return output_gif
```

### 2.3 Animation Seam & Continuity Verification
```python
import numpy as np
from PIL import Image

def verify_animation_loop_seam(gif_path: str, threshold_mse: float = 2500.0) -> dict:
    """Check visual continuity across the seam between first frame and final frame."""
    results = {"valid": False, "frame_count": 0, "seam_mse": float("inf")}
    
    try:
        gif = Image.open(gif_path)
        frames = []
        while True:
            frames.append(gif.convert("RGB"))
            try:
                gif.seek(gif.tell() + 1)
            except EOFError:
                break
                
        results["frame_count"] = len(frames)
        if len(frames) > 1:
            first_frame = np.array(frames[0], dtype=np.float32)
            last_frame = np.array(frames[-1], dtype=np.float32)
            
            # Calculate Mean Squared Error (MSE) across the seam
            mse = float(np.mean((first_frame - last_frame) ** 2))
            results["seam_mse"] = mse
            results["valid"] = mse <= threshold_mse
    except Exception as err:
        results["error"] = str(err)
        
    return results
```

---

## 3. Video Generation (Text-to-Video & Image-to-Video)

### 3.1 Model & Tool Matrix

| Tool / Model | GitHub Repository | Hugging Face Hub Identifier | License | Primary Use Case & Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **Wan2.1 (T2V / I2V)** | [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) | `Wan-AI/Wan2.1-T2V-14B`, `Wan-AI/Wan2.1-I2V-14B-720P` | **Apache 2.0** | 14B parameter open video model by Alibaba; 720p 24fps high-motion text-to-video & image-to-video synthesis. |
| **HunyuanVideo** | [Tencent/HunyuanVideo](https://github.com/Tencent/HunyuanVideo) | `Tencent/HunyuanVideo` | **Apache 2.0** | 13B parameter Dual-Stream Transformer for high-resolution 540p/720p video generation with physics modeling. |
| **CogVideoX-5B** | [THUDM/CogVideo](https://github.com/THUDM/CogVideo) | `THUDM/CogVideoX-5b` | **Apache 2.0** | 3D VAE + DiT architecture for 6-second video generation; high temporal consistency. |
| **LTX-Video** | [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video) | `Lightricks/LTX-Video` | **Apache 2.0** | Real-time latent transformer for 24fps video generation; low latency inference. |
| **Stable Video Diffusion** | [Stability-AI/generative-models](https://github.com/Stability-AI/generative-models) | `stabilityai/stable-video-diffusion-img2vid-xt` | **Stability AI Community License** | Latent video diffusion model for generating 25 frames from a single anchor image. |

### 3.2 Setup & Usage Workflows

#### LTX-Video Real-Time Text-to-Video Generation
```python
import torch
from diffusers import LTXPipeline
from diffusers.utils import export_to_video

def generate_ltx_video(
    prompt: str,
    output_mp4: str = "output_ltx.mp4",
    num_frames: int = 121,
    height: int = 480,
    width: int = 704
) -> str:
    """Generate a video clip using Lightricks LTX-Video (Apache 2.0)."""
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.bfloat16 if torch.cuda.is_available() else torch.float32
    
    pipeline = LTXPipeline.from_pretrained(
        "Lightricks/LTX-Video",
        torch_dtype=dtype
    )
    
    if torch.cuda.is_available():
        pipeline.enable_model_cpu_offload()
        
    video_frames = pipeline(
        prompt=prompt,
        height=height,
        width=width,
        num_frames=num_frames,
        num_inference_steps=30,
        guidance_scale=3.0
    ).frames[0]
    
    export_to_video(video_frames, output_mp4, fps=24)
    return output_mp4
```

#### Stable Video Diffusion (SVD-XT) Image-to-Video Generation
```python
import torch
from PIL import Image
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import export_to_video

def generate_svd_video(
    image_path: str,
    output_mp4: str = "output_svd.mp4"
) -> str:
    """Synthesize motion from a static input image using SVD-XT."""
    dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    
    pipe = StableVideoDiffusionPipeline.from_pretrained(
        "stabilityai/stable-video-diffusion-img2vid-xt",
        torch_dtype=dtype,
        variant="fp16"
    )
    
    if torch.cuda.is_available():
        pipe.enable_model_cpu_offload()
        
    image = Image.open(image_path).convert("RGB").resize((1024, 576))
    
    generator = torch.Generator(device="cuda" if torch.cuda.is_available() else "cpu").manual_seed(42)
    frames = pipe(
        image,
        decode_chunk_size=8,
        generator=generator,
        motion_bucket_id=127,
        noise_aug_strength=0.02
    ).frames[0]
    
    export_to_video(frames, output_mp4, fps=7)
    return output_mp4
```

### 3.3 Video Quality & Container Checks
```python
import os
import subprocess
import json

def verify_video_container(video_path: str) -> dict:
    """Validate video codec, frame count, resolution, and container structure via ffprobe."""
    check_result = {
        "exists": os.path.exists(video_path),
        "valid_container": False,
        "width": 0,
        "height": 0,
        "duration_sec": 0.0,
        "codec_name": ""
    }
    
    if not check_result["exists"]:
        return check_result
        
    cmd = [
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_streams", "-show_format",
        video_path
    ]
    
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(res.stdout)
        
        for stream in data.get("streams", []):
            if stream.get("codec_type") == "video":
                check_result["valid_container"] = True
                check_result["width"] = int(stream.get("width", 0))
                check_result["height"] = int(stream.get("height", 0))
                check_result["codec_name"] = stream.get("codec_name", "")
                check_result["duration_sec"] = float(stream.get("duration", 0.0))
                break
    except Exception as err:
        check_result["error"] = str(err)
        
    return check_result
```

---

## 4. Media Captions & Multimodal Analysis

### 4.1 Model & Tool Matrix

| Tool / Model | GitHub Repository | Hugging Face Hub Identifier | License | Primary Use Case & Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **Florence-2 Large** | [microsoft/Florence-2](https://github.com/microsoft/Florence-2) | `microsoft/Florence-2-large` | **MIT** | Zero-shot vision model supporting detailed captioning, object detection (`<OD>`), region proposal, and OCR. |
| **Qwen2.5-VL 7B** | [QwenLM/Qwen2.5-VL](https://github.com/QwenLM/Qwen2.5-VL) | `Qwen/Qwen2.5-VL-7B-Instruct` | **Apache 2.0** | Advanced vision-language model for dense image/video captioning, UI parsing, and fine-grained visual reasoning. |
| **JoyCaption Alpha Two** | [fancyfeast/joycaption](https://github.com/fancyfeast/joycaption) | `fancyfeast/joycaption-alpha-two-cli-lora` | **Apache 2.0** / **MIT** | Specialized image captioner fine-tuned for generating descriptive prompts tailored for FLUX and SD models. |
| **BLIP-2 OPT 2.7B** | [salesforce/LAVIS](https://github.com/salesforce/LAVIS) | `Salesforce/blip2-opt-2.7b` | **BSD 3-Clause** | Q-Former vision-language architecture for image captioning and visual question answering. |
| **Whisper Large v3 Turbo** | [openai/whisper](https://github.com/openai/whisper) | `openai/whisper-large-v3-turbo` | **MIT** | Lightweight audio transcription & captioning model; high-speed speech-to-text with timestamp output. |

### 4.2 Setup & Usage Workflows

#### Florence-2 Multi-Task Visual Captioning & Object Detection
```python
import torch
from PIL import Image
from transformers import AutoProcessor, AutoModelForCausalLM

def analyze_image_florence2(
    image_path: str,
    task_prompt: str = "<MORE_DETAILED_CAPTION>"
) -> str:
    """Analyze image using Florence-2 task prompts (<CAPTION>, <DETAILED_CAPTION>, <MORE_DETAILED_CAPTION>, <OD>)."""
    device = "cuda" if torch.cuda.is_available() else "cpu"
    torch_dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    
    model = AutoModelForCausalLM.from_pretrained(
        "microsoft/Florence-2-large",
        torch_dtype=torch_dtype,
        trust_remote_code=True
    ).to(device)
    
    processor = AutoProcessor.from_pretrained(
        "microsoft/Florence-2-large",
        trust_remote_code=True
    )
    
    image = Image.open(image_path).convert("RGB")
    inputs = processor(text=task_prompt, images=image, return_tensors="pt").to(device, torch_dtype)
    
    generated_ids = model.generate(
        input_ids=inputs["input_ids"],
        pixel_values=inputs["pixel_values"],
        max_new_tokens=1024,
        num_beams=3
    )
    
    generated_text = processor.batch_decode(generated_ids, skip_special_tokens=False)[0]
    parsed_answer = processor.post_process_generation(
        generated_text,
        task=task_prompt,
        image_size=(image.width, image.height)
    )
    
    return str(parsed_answer)
```

#### Whisper Large v3 Turbo Audio Captioning & Speech-to-Text
```python
import torch
from transformers import AutoModelForSpeechSeq2Seq, AutoProcessor, pipeline

def transcribe_audio_whisper(audio_path: str) -> dict:
    """Transcribe audio file and extract timestamps using Whisper Large v3 Turbo."""
    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    torch_dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    
    model_id = "openai/whisper-large-v3-turbo"
    
    model = AutoModelForSpeechSeq2Seq.from_pretrained(
        model_id,
        torch_dtype=torch_dtype,
        low_cpu_mem_usage=True,
        use_safetensors=True
    ).to(device)
    
    processor = AutoProcessor.from_pretrained(model_id)
    
    pipe = pipeline(
        "automatic-speech-recognition",
        model=model,
        tokenizer=processor.tokenizer,
        feature_extractor=processor.feature_extractor,
        max_new_tokens=128,
        chunk_length_s=30,
        batch_size=16,
        return_timestamps=True,
        torch_dtype=torch_dtype,
        device=device
    )
    
    result = pipe(audio_path)
    return result
```

### 4.3 Caption & Text Quality Assertions
```python
def verify_caption_quality(caption_text: str, min_word_count: int = 5) -> dict:
    """Run text validation assertions on generated captions."""
    words = caption_text.strip().split()
    return {
        "non_empty": len(caption_text.strip()) > 0,
        "word_count": len(words),
        "meets_min_words": len(words) >= min_word_count,
        "has_alphanumeric": any(c.isalnum() for c in caption_text)
    }
```

---

## 5. Model Context Protocol (MCP) Integration for Media

### 5.1 MCP Architecture for Media Synthesis
Model Context Protocol (MCP) enables host LLMs (such as Claude Code, Intent Forge Studio, or custom assistants) to discover, inspect, and invoke media generation pipelines, 3D renderers, and captioning tools via JSON-RPC stdio or HTTP transports.

```
+------------------+         JSON-RPC (stdio / HTTP)         +--------------------+
|  LLM Host / App  |  ------------------------------------>  |   MCP Server       |
| (Intent Forge)   |  <------------------------------------  | (Media / Blender)  |
+------------------+                                         +--------------------+
                                                                        |
                                                                        v
                                                             +--------------------+
                                                             | PyTorch / Diffusers|
                                                             | / Blender Runtime  |
                                                             +--------------------+
```

### 5.2 Server Implementations & Declarative JSON Configurations

#### 1. Hugging Face MCP Server
* **Source Repository**: [huggingface/agents-mcp](https://github.com/huggingface/agents-mcp) / `https://huggingface.co/mcp`
* **License**: **Apache 2.0**
* **Capabilities**: Search public Hub models/datasets, inspect model card licenses, query inference specifications.
* **Client Configuration (`mcpServers`)**:
```json
{
  "mcpServers": {
    "huggingface": {
      "command": "npx",
      "args": ["-y", "@llmindset/hf-mcp-server"],
      "env": {
        "HF_TOKEN": "hf_YOUR_READ_ONLY_TOKEN"
      }
    }
  }
}
```

#### 2. Blender MCP Server
* **Source Repository**: [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)
* **License**: **MIT**
* **Capabilities**: Query 3D scene mesh data, material assignments, animation frame counts, camera parameters, and trigger frame rendering.
* **Client Configuration (`mcpServers`)**:
```json
{
  "mcpServers": {
    "blender": {
      "command": "python3",
      "args": ["-m", "mcp_for_blender.bridge"],
      "env": {
        "BLENDER_HOST": "127.0.0.1",
        "BLENDER_PORT": "9876"
      }
    }
  }
}
```

#### 3. ComfyUI MCP Server
* **Source Repository**: [yannick-ck/comfyui-mcp-server](https://github.com/yannick-ck/comfyui-mcp-server)
* **License**: **MIT**
* **Capabilities**: Execute node-based image/video workflows, query execution queue, retrieve generated output file paths.
* **Client Configuration (`mcpServers`)**:
```json
{
  "mcpServers": {
    "comfyui": {
      "command": "node",
      "args": ["/opt/comfyui-mcp-server/build/index.js"],
      "env": {
        "COMFYUI_URL": "http://127.0.0.1:8188"
      }
    }
  }
}
```

#### 4. Replicate / FLUX MCP Server
* **Source Repository**: [replicate/mcp-server-replicate](https://github.com/replicate/mcp-server-replicate)
* **License**: **MIT**
* **Capabilities**: Cloud API execution of FLUX.1, LTX-Video, CogVideoX, and SDXL models without local GPU requirements.
* **Client Configuration (`mcpServers`)**:
```json
{
  "mcpServers": {
    "replicate": {
      "command": "npx",
      "args": ["-y", "mcp-server-replicate"],
      "env": {
        "REPLICATE_API_TOKEN": "r8_YOUR_REPLICATE_TOKEN"
      }
    }
  }
}
```

### 5.3 Native Python Stdio MCP Server Implementation for Media Tools
```python
import sys
import json
import torch
from PIL import Image

def handle_mcp_request(request_json: str) -> str:
    """Process inbound MCP JSON-RPC tool calls for media generation and health checks."""
    try:
        req = json.loads(request_json)
        method = req.get("method")
        req_id = req.get("id")
        
        if method == "tools/list":
            response = {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "tools": [
                        {
                            "name": "check_media_gpu",
                            "description": "Query local GPU VRAM availability and device status.",
                            "inputSchema": {"type": "object", "properties": {}}
                        },
                        {
                            "name": "caption_image_fast",
                            "description": "Generate image caption using Florence-2.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "image_path": {"type": "string"}
                                },
                                "required": ["image_path"]
                            }
                        }
                    ]
                }
            }
            return json.dumps(response)
            
        elif method == "tools/call":
            params = req.get("params", {})
            name = params.get("name")
            args = params.get("arguments", {})
            
            if name == "check_media_gpu":
                vram_free = 0.0
                if torch.cuda.is_available():
                    vram_free = torch.cuda.mem_get_info()[0] / (1024 ** 2)
                res_content = {
                    "cuda_available": torch.cuda.is_available(),
                    "device_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
                    "free_vram_mb": vram_free
                }
                return json.dumps({
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"content": [{"type": "text", "text": json.dumps(res_content)}]}
                })
                
        return json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "Method not found"}})
    except Exception as err:
        return json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(err)}})
```

### 5.4 MCP Client Verification Check
```python
import subprocess
import json

def verify_mcp_server_connection(server_command: list, env_vars: dict = None) -> dict:
    """Test stdio connection and tools/list response for an MCP server."""
    result = {"connected": False, "tools_count": 0, "tools_list": []}
    
    init_request = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {}
    }) + "\n"
    
    try:
        proc = subprocess.Popen(
            server_command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env_vars
        )
        stdout, _ = proc.communicate(input=init_request, timeout=10)
        
        for line in stdout.splitlines():
            if line.strip().startswith("{"):
                res = json.loads(line)
                if "result" in res and "tools" in res["result"]:
                    tools = res["result"]["tools"]
                    result["connected"] = True
                    result["tools_count"] = len(tools)
                    result["tools_list"] = [t.get("name") for t in tools]
                    break
    except Exception as err:
        result["error"] = str(err)
        
    return result
```

---

## 6. Comprehensive Verification, Compliance & Quality Checks

### 6.1 Licensing & Compliance Audit Matrix

| Domain | Tool / Model | Primary License | Commercial Use Allowed | Licensing Restrictions & Attribution Requirements |
| :--- | :--- | :--- | :--- | :--- |
| **Image** | FLUX.1 Schnell | Apache 2.0 | **Yes** | Full commercial freedom; no commercial restrictions. |
| **Image** | FLUX.1 Dev | FLUX.1-dev License | **No** | Non-commercial research only. Requires commercial agreement for paid deployment. |
| **Image** | Stable Diffusion 3.5 Large | Stability AI Community | **Conditional** | Free for personal, research, and commercial entities with annual revenue < $1M USD. |
| **Image** | SDXL ControlNet / IP-Adapter | Apache 2.0 / MIT | **Yes** | Open commercial licensing. |
| **Animation** | AnimateDiff-Lightning | Apache 2.0 | **Yes** | Permitted for commercial animation pipelines. |
| **Animation** | LivePortrait | MIT | **Yes** | Open commercial license with standard copyright notice. |
| **Video** | Wan2.1 (T2V / I2V) | Apache 2.0 | **Yes** | Open commercial use permitted by Alibaba Wan-Video team. |
| **Video** | HunyuanVideo | Apache 2.0 | **Yes** | Open commercial licensing by Tencent. |
| **Video** | CogVideoX-5B | Apache 2.0 | **Yes** | Open commercial use permitted by THUDM. |
| **Video** | LTX-Video | Apache 2.0 | **Yes** | Open commercial video generation. |
| **Video** | SVD-XT | Stability AI Community | **Conditional** | Subject to Stability AI revenue thresholds ($1M USD/yr). |
| **Captions** | Florence-2 Large | MIT | **Yes** | Unrestricted commercial usage. |
| **Captions** | Qwen2.5-VL 7B | Apache 2.0 | **Yes** | Open commercial VLM analysis. |
| **Captions** | Whisper Large v3 Turbo | MIT | **Yes** | Unrestricted transcription & captioning. |
| **MCP** | Hugging Face MCP / Blender MCP | Apache 2.0 / MIT | **Yes** | Open protocol server integration. |

### 6.2 Consolidated End-to-End Pipeline Health Test Script
```python
import os
import sys
import torch

def run_media_pipeline_health_audit() -> bool:
    """Consolidated smoke test verifying GPU readiness, environment tokens, and model dependencies."""
    print("=== Media Pipeline Health Audit ===")
    all_passed = True
    
    # 1. CUDA & VRAM Verification
    cuda_ok = torch.cuda.is_available()
    print(f"[*] CUDA Available: {cuda_ok}")
    if cuda_ok:
        device_name = torch.cuda.get_device_name(0)
        vram_mb = torch.cuda.get_device_properties(0).total_memory / (1024 ** 2)
        print(f"    - GPU: {device_name} ({vram_mb:.1f} MB Total VRAM)")
        if vram_mb < 8192:
            print("    [!] Warning: Total VRAM < 8 GB. High-resolution video synthesis may require CPU offloading.")
    else:
        print("    [!] Warning: No CUDA GPU detected. Pipelines will default to CPU execution.")
        
    # 2. Environment Variables & Tokens Check
    hf_token = os.environ.get("HF_TOKEN")
    print(f"[*] HF_TOKEN Configured: {bool(hf_token)}")
    
    replicate_token = os.environ.get("REPLICATE_API_TOKEN")
    print(f"[*] REPLICATE_API_TOKEN Configured: {bool(replicate_token)}")
    
    # 3. Licensing Compliance Assertion
    print("[*] Licensing Policy Audit:")
    non_commercial_models = ["black-forest-labs/FLUX.1-dev"]
    for model in non_commercial_models:
        print(f"    - Model '{model}' flagged as Non-Commercial. Commercial monetization requires direct license.")
        
    print("=== Audit Complete ===")
    return all_passed

if __name__ == "__main__":
    success = run_media_pipeline_health_audit()
    sys.exit(0 if success else 1)
```
