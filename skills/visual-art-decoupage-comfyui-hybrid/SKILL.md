---
name: visual-art-decoupage-comfyui-hybrid
version: "1.0.0"
description: >-
  Create studio photography, transparent RGBA cutouts (decoupage), 3-6 layer
  canvas decompositions, pixel-exact hard-mask edits, editable layered SVGs, 8K
  upscales, and depth/normal perception maps by combining Gemini Nano Banana 3
  (v1beta) with local ComfyUI and Real-ESRGAN GPU pipelines.
---

# Visual Art, Decoupage, Vector SVGs & `ComfyUI` Hybrid Pipeline

Route visual workloads intelligently between **Nano Banana 3** (cloud scene reasoning, typography, RGBA, SVG layering, 8K, perception maps) and **local GPU nodes** (`ComfyUI`, `Real-ESRGAN`, local background removal) for zero-marginal-cost batch execution.

## 1. Nano Banana 3 (`gemini-nano-banana-3`) Precision Workflows

> Pin `api_version="v1beta"`, `google-genai >= 3.8.0`, and `timeout >= 300_000` ms. **Omit `max_output_tokens`** and use `thinking_level` `"minimal"`, `"medium"` (default), or `"high"` (**never `"low"`**, which returns HTTP `400`).

1. **Native RGBA Decoupage / Cutouts (`background="transparent"`):**
   - Set `response_format={"type": "image", "background": "transparent", "mime_type": "image/png", "image_size": "2K"}` (never pair `"transparent"` with `"image/jpeg"`).
   - Do **not** mention "white background" or "checkerboard" in the prompt; post-threshold sparse halo pixels at `alpha < 16` for razor-clean edges.
2. **Registered 3-6 Layer Decomposition (Parallax, Motion & PSD Assembly):**
   - Leave `background` unset/`"auto"`, set `mime_type="image/png"`, `thinking_level="high"`, match source `aspect_ratio`, and instruct the model to split the scene into 3-6 full-canvas registered layers without cropping or re-centering (Layer 0 opaque background + Layers 1..N transparent RGBA foregrounds).
3. **Hard-Mask Pixel-Exact Inpainting:**
   - Pass input #1 annotated `{"type": "image_metadata", "reference_type": "base_image"}` and an identical-dimension lossless PNG input #2 annotated `"reference_type": "mask"` (white `> 127` = edit zone; black = locked pixels).
4. **Editable Layered Vector Graphics (`task="svg_layering"`):**
   - Single-turn only (`no previous_interaction_id`, `no tools`, `thinking_level="medium" | "high"`). Extracts both a clean grouped `<svg>` (`<g>` + editable `<text>`) and a flattened PNG preview from `interaction.steps`.
5. **Direct 8K Upscaling (`task="upscale"`):**
   - Pass 1-14 images **with no text prompt** and **omit `aspect_ratio`**. Note `"8K"` requires `>= 2K` input — upscale `1K -> 2K`, then `2K -> 8K`.
6. **Dense Visual Perception Maps:**
   - Request lossless PNG RGB maps for **instance segmentation**, **steerable monocular depth**, and **3D surface normals** (`thinking_level="high"` for complex scenes).

## 2. Hybrid Cloud <-> Local (`ComfyUI` + `Real-ESRGAN`) Routing Matrix

| Workload | Optimal Target | Why |
| :--- | :--- | :--- |
| Complex multi-object composition, exact typography, UI mockups, layered SVGs | **Cloud:** `gemini-nano-banana-3` | Frontier semantic adherence, web/image grounding, editable `<svg>` output |
| 1-20 studio hero cutouts or 3-6 parallax layer decompositions | **Cloud:** `gemini-nano-banana-3` (`v1beta`) | Native alpha synthesis & registered background inpainting behind occluded objects |
| 100-10,000 bulk e-commerce cutouts or frame-by-frame video matting | **Local GPU:** `ComfyUI` (`BiRefNet` / `RMBG-2.0`) | `$0.00` marginal cost, high local throughput |
| Custom character/product LoRA datasets, ControlNet pose locks, texture tiling | **Local GPU:** `ComfyUI` workflows | Full deterministic seed/sampler/LoRA weight control offline |
| Bulk 4x texture/sprite/old-photo restoration | **Local GPU:** `Real-ESRGAN` (`realesrgan-ncnn-vulkan`) | Instant zero-cost local batch upscaling; reserve Nano Banana 3 `8K` for hero key art |
