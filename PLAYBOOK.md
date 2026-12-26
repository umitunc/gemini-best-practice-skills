# Operational Playbook & Daily Production Guide (`PLAYBOOK.md`)

This guide is a **direct-reference operational manual** for day-to-day workflows across software engineering, refactoring, UI/motion craft, games/VR, parametric 3D/CAD, music/vocal production, video cinematography, visual art/decoupage, and autonomous growth.

> **How to Invoke in Any Project:**
> - *"Follow the `gemini-best-practice-skills` constitution and `engineering-spine-plan-to-ship`: run `/grill-me` first, produce a vertical Mermaid PRD, and break it into vertical-slice TDD tickets."*
> - *"Plan this audio/vocal workflow using `music-production-audio-hybrid` and `voice-synthesis-cloning-live-av` with 48 kHz WAV + local Demucs/FFmpeg `-14 LUFS` mastering."*

---

## 1. Quick Decision Map: Workload -> Skill Stack

```mermaid
flowchart TD
    Q["What Are You Building Today?"] --> D1["Software & System Architecture"]
    Q --> D2["UI / UX & Motion Craft"]
    Q --> D3["Games, VR & 3D / CAD"]
    Q --> D4["Music, Vocals & Live Audio"]
    Q --> D5["Video, Broadcast & Visual Art"]
    Q --> D6["Triage, RAG & Growth Pipelines"]

    D1 --> S1["engineering-spine-plan-to-ship + surgical-refactoring-code-review + fullstack-mobile-remote-ops"]
    D2 --> S2["ui-craft-motion-generative-ui + decision-engine-triage (Visual Ratchet)"]
    D3 --> S3["game-development-and-vr (Genie 4) + 3d-design-cad-spatial-web"]
    D4 --> S4["music-production-audio-hybrid (Lyria 4) + voice-synthesis-cloning-live-av"]
    D5 --> S5["video-production-motion-pipeline + remotion-reels-broadcast-storytelling + visual-art-decoupage-comfyui-hybrid"]
    D6 --> S6["decision-engine-triage + deep-research-rag-knowledge + growth-ugc-outreach-automation"]
```

---

## 2. Discipline-by-Discipline Recipes

### A. New Feature Development ([`engineering-spine-plan-to-ship`](./skills/engineering-spine-plan-to-ship/SKILL.md) + [`fullstack-mobile-remote-ops`](./skills/fullstack-mobile-remote-ops/SKILL.md))
1. **Grill First (`/grill-me` — `Carbon High` or `Neon High`):** Lock down ambiguous edge cases, data ownership, and explicit `Out of Scope` items before writing code.
2. **Vertical Architecture Spec (`flowchart TD`):** Diagram every flow vertically (`TD`); define schemas (Zod / TypeScript / Rust struct / SQL) before implementation.
3. **Modularity & Clean Boundaries (`<300–350` lines):** Never exceed 350 lines per source file (no god-files). Keep `Domain` free of UI and database imports.
4. **Vertical-Slice Execution (`Orchestrator` or `Neon Medium` / `Helium`):** Ship each ticket via `Red` (failing test) -> `Green` (minimal code) -> `Refactor` using [`model-routing-token-economy`](./skills/model-routing-token-economy/SKILL.md) and [`constitution-hooks-mcp`](./skills/constitution-hooks-mcp/SKILL.md).
5. **Mobile & Remote Ops Verification:** Use `dart-mcp-server` and on-device `adb screencap` + `logcat` for Flutter/Android; use BOM-free UTF-8 and atomic stdin/Base64 transfers for Linux SSH deploys.

### B. Refactoring & Code Review ([`surgical-refactoring-code-review`](./skills/surgical-refactoring-code-review/SKILL.md) + [`multi-agent-swarm-workflows`](./skills/multi-agent-swarm-workflows/SKILL.md))
1. **Pin Behavior First:** Write characterization tests capturing existing inputs/outputs before touching legacy code.
2. **Separate Structure From Behavior:** Never mix feature additions into a refactor commit; run type-checks and tests after every structural step.
3. **Performance Bridges (e.g., Laravel -> Rust):** Migrate hot loops behind a feature flag using the Strangler Fig pattern and compare outputs against shadow traffic.
4. **Fresh-Eyes PR Review:** Never let the authoring session approve its own diff. Spawn a clean subagent (`Carbon High`) to review with mentor-tone labels (`[blocking]`, `[important]`, `[nit]`, `[praise]`).

### C. UI Craft, Motion & Visual Quality Ratchet ([`ui-craft-motion-generative-ui`](./skills/ui-craft-motion-generative-ui/SKILL.md) + [`decision-engine-triage`](./skills/decision-engine-triage/SKILL.md))
1. **Anti-Slop Visual Floor:** Ban gratuitous purple-blue gradients, heavy borders, and nested card soup. Enforce subtle translucent borders (`1px solid rgba(...)`), `tabular-nums` for numeric columns, and full Light/Dark parity.
2. **Correct Motion Physics:** Incoming elements use **`ease-out`** (`cubic-bezier(0.16, 1, 0.3, 1)`, `150–240ms`), never `ease-in`. Animate only `transform` and `opacity`.
3. **Visual Hill-Climb Ratchet:** Capture desktop (`1440×900`) and mobile (`390×844`) screenshots -> score with `gemini-decision-2` (`--ui-ratchet`, `0` output tokens) -> iterate up to 3 rounds until overflow, contrast, and hierarchy pass.

### D. Game Development, VR (Meta Quest 3) & Interactive Worlds ([`game-development-and-vr`](./skills/game-development-and-vr/SKILL.md))
1. **60-Second Playable Prototype (`Genie 4`):** Before writing engine code, test atmosphere, lighting, and movement live on `models/genie-4` (`v1beta` WebRTC, `24fps` 720p + `48kHz` stereo Foley) with keyboard controls (`WASD`). Always call `session.complete()` on exit to stop billing.
2. **Game Loop & ECS Law:** Never allocate with `new` inside `Update` / `_process` / `requestAnimationFrame`; use **Object Pooling** for projectiles, VFX, and audio. Keep ECS `Component` structs pure data and `System` functions stateless.
3. **Engine & VR Guardrails:** Enforce 100% static typing and typed signals in Godot 4; preserve `.meta` GUIDs and `ScriptableObject` separation in Unity; budget fixed **72/90/120 FPS**, Single-Pass Instanced rendering, baked lighting, and `1.2m–2.5m` diegetic world UI for Meta Quest 3.

### E. 3D Design, Parametric CAD & WebGPU ([`3d-design-cad-spatial-web`](./skills/3d-design-cad-spatial-web/SKILL.md) + [`visual-art-decoupage-comfyui-hybrid`](./skills/visual-art-decoupage-comfyui-hybrid/SKILL.md))
1. **Coordinate & Watertight Law:** Use `Z-Up` (`mm`, bed `Z = 0`) for fabrication/3D printing and convert cleanly to `Y-Up` (`m`) at the WebXR/glTF boundary. Assert `status === 0` and `volume > 0` on every CSG solid.
2. **Zero Memory Leaks:** Wrap `manifold-3d` WASM objects in `withManifoldScope` for deterministic `.delete()`, pass heavy buffers from Web Workers via `Transferable` (`Float32Array`), and call `.dispose()` on Three.js scene teardowns.
3. **Nano Banana 3 -> 3D Perception Bridge:** Generate pixel-aligned **depth** and **surface normal** maps via `gemini-nano-banana-3` (`v1beta`, `image/png`, `thinking_level="high"`). Compress web deliverables via `gltf-transform` (Draco/Meshopt + KTX2).

### F. Music Production, Vocal Cloning & Live Audio ([`music-production-audio-hybrid`](./skills/music-production-audio-hybrid/SKILL.md) + [`voice-synthesis-cloning-live-av`](./skills/voice-synthesis-cloning-live-av/SKILL.md))
1. **Cloud Composition & Surgical Stem Editing (`lyria-4`, `v1beta`):** Always request uncompressed **48 kHz stereo WAV** (`mime_type="audio/wav"`). Specify BPM, key (e.g., `116 BPM, D minor`), meter, and section structure explicitly. Provide **instrumental-only** audio references (vocal uploads are rejected). Use `previous_interaction_id` for multi-turn time-range inpainting or single-stem edits; use `lyria-3.5` for image-to-music.
2. **Local Lossless Studio Chain:** Keep all intermediates in **24-bit PCM WAV** (never MP3). Separate stems locally with `Demucs` (`htdemucs_ft --int24`) -> run local **RVC** if converting vocal timbre -> master via `scripts/audio_master_lufs.py` (two-pass `FFmpeg` EBU R128) to **`-14.0 LUFS`** and **`-1.0 dBTP` True Peak**.
3. **Studio TTS & Live AV (`gemini-3.8-flash-tts` & `gemini-live-1`):** Place only spoken text and inline tags (`<short pause>`, `<breath>`, `<sigh>`) inside the TTS script; define identity in `-v` / `voices create` and delivery tone in `--style`. For browser-based real-time voice/video, connect via WebRTC using short-lived backend-minted `auth_tokens/...`.

### G. Video Production, Visual Art & Broadcast Reels ([`video-production-motion-pipeline`](./skills/video-production-motion-pipeline/SKILL.md) + [`visual-art-decoupage-comfyui-hybrid`](./skills/visual-art-decoupage-comfyui-hybrid/SKILL.md) + [`remotion-reels-broadcast-storytelling`](./skills/remotion-reels-broadcast-storytelling/SKILL.md))
1. **Locked Keyframe Cinema Pipeline:** Instead of jumping straight from text to video, generate locked first (and optional last) frames with `Nano Banana 3`, then pass them to `gemini-omni-1.2-flash` (*"Use this image as the starting frame..."*). Draft motion at `360p/720p`, render approved takes at `1080p/4K`, and extend up to `30s` with `previous_interaction_id`. Append **`"Keep everything else the same."`** when editing video; strip source audio with `ffmpeg -an` before uploading if regenerating sound from scratch.
2. **Cloud + Local Visual Hybrid:**
   - **Nano Banana 3 (`v1beta`):** Native transparent RGBA cutouts (`background="transparent"`), single-call 3–6 layer splits (parallax/motion), pixel-accurate `base_image + mask` edits, editable layered **`svg_layering`**, and `2K -> 8K` upscaling.
   - **Local GPU (`ComfyUI` + `Real-ESRGAN`):** Custom LoRA/ControlNet batches, bulk background removal (`BiRefNet`), and zero-cost 4× upscaling.
3. **Programmatic 9:16 Remotion Broadcast (`v1.1.0`):** Ban sterile slide-deck cards; enforce a `1.3s` in-media-res hook, `CameraRig` pattern interrupts every `2–3s`, an open-loop 4-act arc, a 4-pose **2D mascot with 30fps RMS lip-sync**, and multi-frame `remotion still` QA.

### H. Bulk Triage, Multimodal RAG & Autonomous Growth ([`decision-engine-triage`](./skills/decision-engine-triage/SKILL.md) + [`deep-research-rag-knowledge`](./skills/deep-research-rag-knowledge/SKILL.md) + [`growth-ugc-outreach-automation`](./skills/growth-ugc-outreach-automation/SKILL.md))
1. **Zero-Output-Token Triage (`gemini-decision-2`):** Never pay generative LLMs to emit text when scoring thousands of leads, records, or viral hooks. Call `client.decisions.create` to score candidates in sub-second latency and send only the top 10–20% to `Neon`/`Carbon`.
2. **Right-Sized RAG:** Skip vector DBs for stable corpora under `600K` tokens—use **1M Context + Implicit Cache**. Use **Managed File Search** for zero-infra cited search, and **`gemini-embedding-2`** (separate calls per item with `task: ... | query: ...`) for custom multimodal retrieval.
3. **Safe Growth Automation:** Maps/Web discovery (`Helium` + `Firecrawl Local`) -> live mobile/desktop DOM audit (`browser`) -> `gemini-decision-2` filtering -> parallel `/swarm` custom demos & media -> **draft-only** export locked by `hooks.json`.

---

## 3. Token-Economy Golden Checklist

- [ ] Are plugin [`rules/AGENTS.md`](./rules/AGENTS.md) and global `~/.gemini/GEMINI.md` strictly **under 60 lines**?
- [ ] Did I spawn a **subagent (`invoke_subagent`)** or **`Orchestrator`** instead of toggling `thinking_level` mid-session?
- [ ] Did I **batch independent reads, searches, and edits** in parallel within a single turn?
- [ ] Did I route yes/no filtering, classification, and 1–10 rubric scoring to **`gemini-decision-2` (`0` output tokens)** instead of `Neon`/`Carbon`?
- [ ] Did I offload format conversion, `-14 LUFS` mastering, `Demucs` stem splitting, 4× `Real-ESRGAN` upscaling, and static checks (`verify_repo.py`) to **zero-token local tools**?
