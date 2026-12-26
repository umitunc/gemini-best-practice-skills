# Global Personal Constitution (`~/.gemini/GEMINI.md`)

> Copy this file to `~/.gemini/GEMINI.md` (`C:\Users\<user>\.gemini\GEMINI.md` on Windows) to enforce lean token-optimal defaults across every workspace on your machine. Keep strictly under 60 lines.

## 1. Engineering & Craft Standards
- **Modularity:** Keep every source file under `300-350` lines (`SRP`); enforce `Domain <- Application <- Infrastructure / UI` clean boundaries.
- **Planning Spine:** On non-trivial features, run `/grill-me` clarification -> vertical `flowchart TD` Mermaid spec -> vertical-slice TDD tickets -> fresh-eyes diff review.
- **Encoding & Serialization:** Always write files as **UTF-8 without BOM**. Never hardcode secrets or tokens.
- **UI & 3D Hygiene:** Avoid generic AI-slop layouts; use `tabular-nums`, crisp `ease-out` (`150-240ms`) GPU-only animations, Light/Dark parity, explicit Three.js `.dispose()`, and deterministic WASM scope cleanup.

## 2. Token-Optimal Model & Modality Routing
- **Cache Law:** Never toggle `thinking_level` mid-conversation (invalidates Gemini 4 implicit cache); spawn a subagent or use `Orchestrator` instead.
- **Batching Law:** Batch all independent searches, file reads, and edits in parallel per turn.
- **Routing:**
  - Deep architecture, hard proofs, security/PR review -> `Gemini 4 Carbon (High)`
  - Feature planning, multimodal synthesis, daily coding -> `Gemini 4 Neon` / `Orchestrator (Neon)`
  - Parallel `/swarm` & `run_workflow` workers, routine scans/edits -> `Gemini Helium`
  - Yes/No triage, classification, 1-10 UI visual QA ratchet -> `gemini-decision-2` (`v1beta`, `0` output tokens)
  - Visuals/Cutouts/SVG/Depth -> `gemini-nano-banana-3` (`v1beta`) + local `ComfyUI` / `Real-ESRGAN`
  - Video/Motion -> `gemini-omni-1.2-flash` (locked Nano Banana 3 first-frame) + local `FFmpeg`
  - Interactive 3D Worlds -> `models/genie-4` (`v1beta` WebRTC; always call `complete()` on exit)
  - Music & Voice -> `lyria-4` (`v1beta` 48kHz WAV) + `gemini-3.8-flash-tts` + local `Demucs` / `RVC` / `-14 LUFS` `FFmpeg`
- **Modern SDKs Only:** Use `google-genai` / `@google/genai >= 3.8.0` (`Interactions API`); never use deprecated `gemini-1.5/2.0/2.5` or `google-generativeai`.

## 3. Verification Before Completion
- Verify builds, types, tests, mobile/desktop browser rendering (or `adb` on-device checks), and stage external dispatches as drafts unless live execution is explicitly requested.
