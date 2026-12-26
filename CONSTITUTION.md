# Gemini & Antigravity Engineering & Production Constitution (`CONSTITUTION.md`)

This document defines the **architectural theory** behind every rule, model-routing decision, and progressive-disclosure skill in `gemini-best-practice-skills`. Agents read the lean [`rules/AGENTS.md`](./rules/AGENTS.md) (`<60` lines) on every turn; the deeper rationale and systems principles live here.

---

## Article 1 — The Harness Theorem

A foundation model's raw intelligence (`Gemini 4 Carbon` / `Neon`) is multiplied by the capabilities of its **harness**:
- **Browser Chat Window:** Leaving a world-class chef in an empty room with a microwave. It cannot inspect the file tree, compile code, verify mobile overflow in a browser, or recover from its own errors.
- **Full-Featured Antigravity Harness:** Giving that same chef a complete studio kitchen—local GPU/CLI tools (`FFmpeg`, `ComfyUI`, `Demucs`, `ADB`), live browser inspection, multi-agent orchestration (`run_workflow`, `/swarm`), and deterministic safety hooks (`hooks.json`).

**Law:** Never leave production work in abstract text chat. Prove every output through its native verification loop (build, test, screenshot, LUFS measurement, or watertight manifold check).

---

## Article 2 — Context Entropy & Progressive Disclosure

Every unnecessary line stuffed into a system prompt reduces attention signal-to-noise ratio and gets billed repeatedly on every tool turn.

1. **Always-On Layer ([`rules/AGENTS.md`](./rules/AGENTS.md) <= 60 lines):** Holds only project boundaries, verification commands, the model routing table, and 4–5 non-negotiable guardrails.
2. **On-Demand Layer (`skills/<name>/SKILL.md` <= 180 lines):** Agents initially load only each skill's YAML `name` and `description`. Full procedures enter context strictly when a task enters that domain.
3. **Deep Reference & Executable Layer (`references/` & `scripts/`):** Long parameter matrices live under `references/`, and complex shell/DSP/API pipelines live under `scripts/` at zero standing context cost.

---

## Article 3 — Implicit Prefix Cache Physics

In the Gemini 4 architecture, implicit context caching delivers a **90–95% input token discount** across consecutive turns sharing an identical prefix. However:

- **The `thinking_level` Serialization Law:** Gemini 4 serializes `thinking_level` at the very start of the prompt prefix. Toggling effort mid-session (`High` -> `Low` or vice versa) invalidates the cache key from byte 0 and forces the entire conversation history to be re-processed at full price.
- **Architectural Fix:** Keep the primary session's `thinking_level` constant. Delegate tasks that require a different effort tier or fresh context to isolated subagents via `Orchestrator`, `invoke_subagent`, or `run_workflow`.

---

## Article 4 — System-1 / System-2 Cognitive Split (`gemini-decision-2`)

The distinction between fast intuitive judgment (System-1) and deep analytical synthesis (System-2) maps directly onto agent architecture:

- **System-1 (`gemini-decision-2`):** For yes/no gating (`noul` `[0, 1]`), categorical routing (`choice`), and 1–10 rubric scoring (`score`), it emits **`0` output tokens** (~600ms latency). Use it to filter 80% of noisy candidates at the door and objectively score rendered UI/media in a **Visual Hill-Climb Ratchet (`v1 -> v2 -> v3`)**.
- **System-2 (`Gemini 4 Carbon` / `Neon`):** Reserve generative frontier reasoning for high-signal targets that pass System-1 triage, and for deep architecture, algorithms, code, or storytelling.

---

## Article 5 — Cloud Frontier + Local Hardware Symbiosis

The optimal production pipeline is neither "cloud-only" nor "local-only"—it routes each workload to the layer with the strongest physical advantage:

- **Cloud Frontier Layer:** `1M`-context multi-file reasoning (`Carbon`/`Neon`), typography-accurate visual/SVG/RGBA synthesis (`Nano Banana 3`), locked-keyframe video (`Omni 1.2 Flash`), real-time interactive worlds (`Genie 4`), multi-turn 48 kHz music composition (`Lyria 4`), and expressive TTS (`Gemini 3.8 TTS`).
- **Local Hardware Layer (GPU / CPU / WASM):** Lossless 24-bit WAV stem separation (`Demucs`), custom vocal timbre conversion (`RVC`), batch LoRA/ControlNet pipelines (`ComfyUI`), zero-cost 4× upscaling (`Real-ESRGAN`), EBU R128 `-14 LUFS` mastering and video assembly (`FFmpeg`), watertight CSG modeling (`manifold-3d` / `build123d`), and real device validation (`ADB`).

---

## Article 6 — Deterministic Hook Assurance (Code Gates Over Prompts)

Safety, encoding hygiene, and release discipline must never rely on polite natural-language reminders alone:
- Destructive shell commands and unapproved live mutations are intercepted at runtime by [`hooks.json`](./hooks.json) (`PreToolUse`).
- UTF-8 BOM contamination, leaked API keys, `AGENTS.md` bloat (>60 lines), broken Markdown links, and invalid SemVer manifests are deterministically rejected by [`scripts/verify_repo.py`](./scripts/verify_repo.py) and [`tests/`](./SECURITY.md).
- Outbound emails, DMs, or production database writes always pass through a **draft-first / human-in-the-loop** gate.
