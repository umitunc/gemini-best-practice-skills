---
name: model-routing-token-economy
version: "1.0.0"
description: >-
  Select the optimal Gemini and Antigravity model, thinking effort level, cache
  strategy, and local-vs-remote compute target to maximize output quality while
  minimizing token spend and quota burn. Activate when planning multi-step work,
  choosing between Carbon, Neon, Helium, Orchestrator, or Decisions API, or
  optimizing API latency and billing.
---

# Model Routing & Token Economy

Use this skill to assign every task to the cheapest, fastest model capable of frontier-grade execution without invalidating implicit prompt caches.

## 1. The 5 Laws of Token Conservation

1. **Never Toggle `thinking_level` Mid-Conversation:** In Gemini 4 (`gemini-4-neon`, `gemini-4-carbon`, `gemini-4-hydrogen`), `thinking_level` serializes at the very start of the system prompt prefix. Changing effort (`Low` <-> `High`) mid-thread invalidates **100% of the implicit context cache** (losing the 90-95% cached input discount). Keep effort fixed per thread; spawn a subagent when you need a different effort tier.
2. **Keep `AGENTS.md` / `GEMINI.md` Under 60 Lines:** Always-on rule files inject into every turn (`20,000`-token aggregate rules budget). Store only directory map, verification commands, routing rules, and hard safety gates in `AGENTS.md`; put domain SOPs in progressive-disclosure `skills/<name>/SKILL.md` and `references/`.
3. **Batch Every Independent Operation Per Turn:** Every agent turn re-sends the trajectory prefix. Issue all independent searches, file reads, and multi-file edits in parallel in a single turn.
4. **Zero-Output-Token Classification (`gemini-decision-2`):** Never ask a generative LLM to output JSON strings for closed-ended Yes/No filtering, categorical routing, or 1-10 rubric scoring. Route those to `gemini-decision-2` (`0` output tokens, ~600ms latency).
5. **Use `Orchestrator` or Tiered Subagents for Execution:** Plan with `Carbon (High)` or `Neon (High)`, then execute routine file edits, scans, and boilerplate tests on `Gemini Helium` (or `Orchestrator`, which pairs planner + executor bi-directionally).

## 2. Canonical 2026 Model Routing Matrix

| Task Archetype | Antigravity Surface | Gemini API ID | Thinking Effort |
| :--- | :--- | :--- | :--- |
| Deep system architecture, hard math/scientific proofs, subtle race conditions, security audits | `Gemini Carbon (High)` | `gemini-4-carbon` | `High` |
| End-to-end feature planning, complex coding, multimodal synthesis | `Gemini Neon` / `Orchestrator (Neon)` | `gemini-4-neon` | `High` (plan) -> `Medium` (build) |
| High-frequency coding, parallel subagent workers (`/swarm`, `run_workflow`) | `Gemini Helium` | `gemini-helium` | `Medium` / `High` |
| High-throughput lightweight transforms, log parsing, cheap fan-out | `flash_lite` subagent | `gemini-3.5-flash-lite` | `Minimal` / `Low` |
| Calibrated Yes/No (`noul`), `choice`, and 1-10 rubric scoring over text/image/audio/video/PDF | Script / CLI (`gemini-api decide`) | `gemini-decision-2` (`v1beta`) | N/A (`0` output tokens) |
| Exhaustive multi-source web/literature synthesis | CLI / SDK (`background=True`) | `deep-research-preview-04-2026` | Managed Agent (`v1beta`) |
| Isolated Linux code execution & repo tasks | CLI / SDK (`environment="remote"`) | `antigravity-preview-09-2026` | Managed Agent (`v1beta`) |

For modality-specific models (Nano Banana 3, Omni 1.2 Flash, Genie 4, Lyria 4, Gemini 3.8 TTS, Transcribe 1, Live 1 / Duplex 1, Embedding 2), consult [references/modality-routing-matrix.md](./references/modality-routing-matrix.md).

## 3. Local vs. Remote Compute Decision Rule

- **Run Locally (Zero Token Cost):** Deterministic AST/regex checks, `ffmpeg`/`ffprobe` media prep, `Demucs` stem separation, `RVC` voice timbre conversion, `Real-ESRGAN` batch upscaling, `ComfyUI` custom LoRA batches, `Firecrawl Local` scraping, `gltf-transform` compression, and unit/E2E test suites.
- **Run on Cloud / Gemini API:** Cross-repository reasoning (`1M` context), calibrated multimodal rubric scoring (`gemini-decision-2`), complex scene typography/RGBA/SVG generation (`gemini-nano-banana-3`), coherent keyframe video generation (`gemini-omni-1.2-flash`), 48kHz multi-turn music arrangement (`lyria-4`), and interactive world simulation (`models/genie-4`).

## 4. Verification Step

Before launching a large multi-agent or batch API job, estimate total tokens (including `cache_read_tokens` on multi-turn tool loops) and wrap `run_workflow` fan-outs in `with_budget(max_tokens=..., max_agents=..., max_seconds=...)`.
