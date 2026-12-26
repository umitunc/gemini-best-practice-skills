# Gemini & Antigravity Constitution (`AGENTS.md`)

> Keep this constitution under 60 lines to preserve implicit prompt cache and context budget. Deep domain SOPs live in `skills/` (auto-loaded via `.agents/skills.json` on demand).

## 1. Architecture & Modularity Laws
- **No God-Files:** Keep source files under `300-350` lines; split by vertical feature or domain boundary.
- **Clean Boundaries:** Enforce `Domain <- Application <- Infrastructure / UI`. Never leak UI state into core engines or raw DB/SDK clients into presentation views.
- **Engineering Spine:** For non-trivial builds, follow `Grill (/grill-me) -> Spec (vertical flowchart TD) -> Atomic Tickets -> TDD Slice -> Fresh-Eyes Review`.
- **Encoding Hygiene:** Write all source, JSON, and Markdown files as UTF-8 **without BOM**.

## 2. Token Economy & Model Routing Matrix
| Workload / Phase | Default Model / Surface | Effort / Notes |
| :--- | :--- | :--- |
| Architecture, hard proofs, cross-repo refactor, security audit | `Gemini 4 Carbon` | `High` (lowest hallucination on complex proofs) |
| Daily feature planning, multimodal synthesis, end-to-end coding | `Gemini 4 Neon` or `Orchestrator (Neon)` | `High` to plan -> `Medium` to execute |
| High-frequency edits, file scans, `/swarm` & `run_workflow` workers | `Gemini Helium` (fallback: `Hydrogen` / `3.5 Flash-Lite`) | `Medium` / `Low` (fast parallel fan-out) |
| Yes/No filtering, classification, 1-10 rubric & UI visual QA | `gemini-decision-2` (`v1beta` Decisions API) | `0` output tokens (~600ms batch triage) |
| Studio stills, RGBA cutouts, 3-6 layer splits, SVG, depth/normals | `gemini-nano-banana-3` (`v1beta`) + local `ComfyUI`/`Real-ESRGAN` | Hybrid cloud precision + local batch GPU |
| Video generation, locked keyframes, R2V, 30s extension | `gemini-omni-1.2-flash` + local `FFmpeg` | Lock frame 1 from Nano Banana 3 |
| Interactive 24fps 3D world & game level prototyping | `models/genie-4` (`v1beta` Live Interactions WebRTC) | Call `complete()` on exit to stop billing |
| Music (48kHz WAV, stem/time inpaint) & expressive TTS / Live AV | `lyria-4`, `gemini-3.8-flash-tts`, `gemini-live-1` + local `Demucs`/`RVC` | Master to `-14 LUFS` / `-1.0 dBTP` |

## 3. Non-Negotiable Token & Safety Guardrails
1. **Never Toggle `thinking_level` Mid-Session:** `thinking_level` serializes first in Gemini 4's prefix; changing it mid-thread busts 100% of implicit cache. Delegate to a subagent instead.
2. **Batch Parallel Operations:** Issue all independent file reads, searches, and edits in a single turn.
3. **Current SDKs Only:** Use `google-genai >= 3.8.0` (Python) and `@google/genai >= 3.8.0` (TS/JS) via `client.interactions` (`v1` default; explicit `v1beta` for Decisions, Agents, Live, Genie 4, Lyria 4, Transcribe 1, Nano Banana 3 8K/PNG/masks). Never use deprecated `gemini-2.5/2.0/1.5` or `google-generativeai`.
4. **Deterministic Verification:** Run `python scripts/verify_repo.py` (or project build/test + live browser mobile/desktop visual check) before declaring work complete.
5. **External Dispatch Safety:** Never auto-send live outreach emails/DMs, mutate production servers without backup/approval, or commit secrets/API keys.
