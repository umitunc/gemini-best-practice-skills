# Gemini & Antigravity Best Practice Skills

<p align="center">
  <img src="./assets/logo.svg" width="112" height="112" alt="Gemini Best Practice Skills Logo" />
</p>

<p align="center">
  <a href="https://truncgil.com" title="Truncgil"><img src="./assets/truncgil.svg" width="134" height="43" alt="" /></a>
</p>

<p align="center">
  <a href="https://github.com/umitunc/gemini-best-practice-skills/actions/workflows/verify.yml"><img src="https://github.com/umitunc/gemini-best-practice-skills/actions/workflows/verify.yml/badge.svg" width="320" height="20" alt="" /></a>
  <a href="./LICENSE"><img src="./assets/badges/license-mit.svg" width="92" height="20" alt="" /></a>
  <a href="./CHANGELOG.md"><img src="./assets/badges/version.svg" width="100" height="20" alt="" /></a>
  <a href="./docs/IMPLEMENTATION_PLAN.md"><img src="./assets/badges/agy-strict.svg" width="170" height="20" alt="" /></a>
  <a href="./SECURITY.md"><img src="./assets/badges/zero-telemetry.svg" width="194" height="20" alt="" /></a>
</p>

<p align="center">
  <a href="https://truncgil.com">truncgil.com</a> ·
  <a href="./LICENSE">MIT License</a> ·
  <a href="./CHANGELOG.md">Changelog (v1.2.0)</a> ·
  <a href="./SECURITY.md">Security &amp; Zero-Telemetry</a> ·
  <a href="./docs/IMPLEMENTATION_PLAN.md">Architecture Plan</a>
</p>

> A strict-validated **Google Antigravity Plugin**, **Engineering & Creative Constitution**, **Token-Optimal Model Router**, **Zero-Network Safety Hooks (`hooks.json`)**, and **17 SemVer-Versioned Progressive-Disclosure Agent Skills (`SKILL.md`)** compatible with **Google Antigravity**, **Gemini CLI**, **Claude Code**, **Cursor**, **GitHub Copilot**, and **Codex CLI**.

---

## One-Step Installation (Google Antigravity Plugin)

Install all 17 skills, the lean `<60`-line constitution (`rules/AGENTS.md`), and offline safety hooks into `~/.gemini/config/plugins/gemini-best-practice-skills` in a single command—**zero `sudo`/Admin required, zero edits to `~/.gemini/config/config.json`**.

### Windows (PowerShell One-Liner)
```powershell
irm https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.ps1 | iex
```

### macOS & Linux (Bash One-Liner)
```bash
curl -fsSL https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.sh | bash
```

### Optional Flags (Global `GEMINI.md`, Dry-Run, Inspect-First & Uninstall)
```bash
# macOS / Linux: also install lean <60-line ~/.gemini/GEMINI.md (auto-backs up any existing file)
curl -fsSL https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.sh | bash -s -- --with-global-constitution

# Inspect & dry-run first before writing anything to disk
curl -fsSL https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.sh -o install.sh
bash install.sh --dry-run

# Clean uninstall
bash install.sh --uninstall
```
```powershell
# Windows: also install lean <60-line ~/.gemini/GEMINI.md (auto-backs up any existing file)
$env:GBPS_WITH_GLOBAL_CONSTITUTION="1"; irm https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.ps1 | iex
```

### Alternative CLI Installers (Cross-Agent)
```bash
# Official Antigravity CLI (from a local clone)
agy plugin validate . --strict
agy plugin install .

# Universal Agent Skills CLI (Claude Code, Cursor, Copilot, Codex, Antigravity)
npx skills@latest add umitunc/gemini-best-practice-skills

# Gemini CLI
gemini skills install https://github.com/umitunc/gemini-best-practice-skills.git
```

---

## User Trust, Security & Reliability Guarantees

Every commit is continuously verified on **Ubuntu, Windows, and macOS** via GitHub Actions. Full threat model and inspect-first instructions live in **[SECURITY.md](./SECURITY.md)** and **[docs/IMPLEMENTATION_PLAN.md](./docs/IMPLEMENTATION_PLAN.md)**.

| Security / Quality Invariant | How It Is Proven |
| :--- | :--- |
| **Zero Network / Zero Telemetry Hooks** | `tests/test_security_and_trust.py` AST-parses `scripts/hook_guard.py` and blocks any import outside `{json, re, sys}` and any network, file-write, `subprocess`, or `eval` call. |
| **Fail-Open `protojson` Resilience** | `tests/test_hook_guard.py` fuzzes empty inputs, broken JSON, UTF-8 BOMs, binary garbage, and 200 KB payloads—asserting exit `0` and valid `protojson` output with zero stderr noise. |
| **Non-Destructive Atomic Installer** | `tests/test_installer.py` proves `--dry-run` touches 0 bytes, `config.json` is never modified, custom `GEMINI.md` files get `.bak` backups, and `--uninstall` preserves sibling plugins. |
| **Official `agy --strict` Compliance** | `scripts/verify_repo.py` and `tests/test_constitution_and_manifest.py` enforce `folder == frontmatter.name`, strict SemVer, `<=60`-line rules, UTF-8 without BOM, and zero broken Markdown links. |

---

## System Architecture

```mermaid
flowchart TD
    U["User Intent"] --> C["rules/AGENTS.md (<60-line Lean Constitution)"]
    C --> R["Token & Model Router (Implicit Cache Safe)"]
    R -->|"Deep Architecture / Security / Proofs"| M1["Gemini 4 Carbon (High)"]
    R -->|"End-to-End Planning & Coding"| M2["Gemini 4 Neon / Orchestrator"]
    R -->|"Parallel Workers & Fast Execution"| M3["Gemini Helium (run_workflow / /swarm)"]
    R -->|"Yes-No / Classification / 1-10 Rubric"| M4["gemini-decision-2 (0 Output Tokens, ~600ms)"]
    R -->|"Image / Video / World / Music / Voice"| M5["Nano Banana 3 + Omni 1.2 + Genie 4 + Lyria 4 + TTS 3.8"]
    M5 <-->|"Zero-Cost Local GPU Hybrid"| L["Local GPU & CLI: ComfyUI + Real-ESRGAN + Demucs + RVC + FFmpeg + CAD/WASM"]
    M1 & M2 & M3 & M4 & L --> G["Deterministic Quality & Safety Gate (hooks.json + verify_repo.py + Visual Ratchet)"]
```

Read the theoretical foundation in **[CONSTITUTION.md](./CONSTITUTION.md)** and discipline-by-discipline operational recipes in **[PLAYBOOK.md](./PLAYBOOK.md)**.

---

## Categorized Skills Index (17 Skills, `Plugin v1.2.0`)

### I. Constitution, Token Economy & Multi-Agent Orchestration
| # | Skill | Version | Focus & Trigger |
| :--- | :--- | :---: | :--- |
| 01 | [`model-routing-token-economy`](./skills/model-routing-token-economy/SKILL.md) | `1.0.0` | `Carbon`, `Neon`, `Helium`, and `Orchestrator` selection, `thinking_level` cache preservation, and local/cloud cost routing ([Modality Matrix](./skills/model-routing-token-economy/references/modality-routing-matrix.md)) |
| 02 | [`decision-engine-triage`](./skills/decision-engine-triage/SKILL.md) | `1.0.0` | `gemini-decision-2` **0-output-token** triage and UI screenshot **Visual Hill-Climb Ratchet (`v1 -> v3`)** ([`decision_triage.py`](./skills/decision-engine-triage/scripts/decision_triage.py)) |
| 03 | [`multi-agent-swarm-workflows`](./skills/multi-agent-swarm-workflows/SKILL.md) | `1.0.0` | `invoke_subagent`, budget-guarded (`with_budget`) Python `run_workflow`, `/swarm` parallel workers, and **Fresh-Eyes Critic** loops |
| 04 | [`constitution-hooks-mcp`](./skills/constitution-hooks-mcp/SKILL.md) | `1.0.0` | `<60`-line `AGENTS.md`, `plugin.json`, `protojson`-compliant `hooks.json` safety gates, Streamable HTTP MCP, and `Firecrawl Local` |

### II. Software Engineering, Refactoring, Mobile/Ops & UI Craft
| # | Skill | Version | Focus & Trigger |
| :--- | :--- | :---: | :--- |
| 05 | [`engineering-spine-plan-to-ship`](./skills/engineering-spine-plan-to-ship/SKILL.md) | `1.0.0` | Anti-vibe-coding spine: `/grill-me` interview -> vertical `flowchart TD` Spec/PRD -> vertical-slice tickets -> `<350`-line SOLID/Clean Architecture TDD |
| 06 | [`surgical-refactoring-code-review`](./skills/surgical-refactoring-code-review/SKILL.md) | `1.0.0` | Characterization tests, Strangler Fig migrations (e.g., PHP/Laravel -> Rust), AST-safe refactoring, and mentor-tone PR reviews |
| 07 | [`fullstack-mobile-remote-ops`](./skills/fullstack-mobile-remote-ops/SKILL.md) | `1.0.0` | Laravel/Rust/TS backends, Flutter (`dart-mcp-server`) & Android (`compose-preview`, `adb screencap`/`logcat`) device verification, BOM-free atomic SSH deploys |
| 08 | [`ui-craft-motion-generative-ui`](./skills/ui-craft-motion-generative-ui/SKILL.md) | `1.0.0` | Anti-slop visual craft, physics-backed `ease-out` motion (`150–240ms`), Light/Dark parity, `break-ui` stress testing, and `<agent-embed>` widgets |

### III. Game Development, VR/XR & Parametric 3D / CAD
| # | Skill | Version | Focus & Trigger |
| :--- | :--- | :---: | :--- |
| 09 | [`game-development-and-vr`](./skills/game-development-and-vr/SKILL.md) | `1.0.0` | 60-second playable 24fps 3D world prototyping with `models/genie-4`, ECS data-oriented architecture, zero-allocation game loops, Godot 4 / Unity / Meta Quest 3 VR (72/90/120 FPS) |
| 10 | [`3d-design-cad-spatial-web`](./skills/3d-design-cad-spatial-web/SKILL.md) | `1.0.0` | Parametric CAD (`Z-Up mm`, `build123d`, `OpenSCAD`, `manifold-3d` WASM `withManifoldScope`), Blender MCP, `gltf-transform` Draco/Meshopt, and leak-free `Three.js` / `WebGPU` (`TSL`) |

### IV. Music, Vocal Engineering, Video Production & Visual Art
| # | Skill | Version | Focus & Trigger |
| :--- | :--- | :---: | :--- |
| 11 | [`music-production-audio-hybrid`](./skills/music-production-audio-hybrid/SKILL.md) | `1.0.0` | `lyria-4` (`v1beta` 48 kHz WAV, time-range inpainting, single-stem editing) + `lyria-3.5` + local `Demucs` 24-bit stem splitting and `-14 LUFS` / `-1.0 dBTP` mastering ([`audio_master_lufs.py`](./skills/music-production-audio-hybrid/scripts/audio_master_lufs.py)) |
| 12 | [`voice-synthesis-cloning-live-av`](./skills/voice-synthesis-cloning-live-av/SKILL.md) | `1.0.0` | `gemini-3.8-flash-tts` (Voice Design/Replication + `<breath>` tags), local `RVC` timbre pipeline, `gemini-transcribe-1` (8-hour), and WebRTC `gemini-live-1` / `duplex-1` |
| 13 | [`video-production-motion-pipeline`](./skills/video-production-motion-pipeline/SKILL.md) | `1.1.0` | **Locked Keyframe Studio Method**: `Nano Banana 3` first-frame -> `gemini-omni-1.2-flash` (4K, R2V, `"Keep everything else the same."`, 30s extension) + local `FFmpeg` |
| 14 | [`visual-art-decoupage-comfyui-hybrid`](./skills/visual-art-decoupage-comfyui-hybrid/SKILL.md) | `1.0.0` | `gemini-nano-banana-3` (`v1beta` native RGBA cutouts, 3–6 layer splits, hard masks, editable layered SVG, 8K, depth/normal maps) + local `ComfyUI` & `Real-ESRGAN` |
| 17 | [`remotion-reels-broadcast-storytelling`](./skills/remotion-reels-broadcast-storytelling/SKILL.md) | `1.1.0` | **Anti-Slide-Deck 9:16 Remotion Broadcast Standard**: `1.3s` in-media-res hook, `2s` `CameraRig` pattern interrupts, open-loop 4-act storytelling, 4-pose **2D mascot + 30fps RMS lip-sync**, and visual QA |

### V. Knowledge Architecture, Multimodal RAG & Autonomous Growth
| # | Skill | Version | Focus & Trigger |
| :--- | :--- | :---: | :--- |
| 15 | [`deep-research-rag-knowledge`](./skills/deep-research-rag-knowledge/SKILL.md) | `1.0.0` | `1M` cached context vs. Managed File Search vs. `gemini-embedding-2` (unified multimodal MRL vectors, single-chunk rule) vs. `deep-research-preview-04-2026` |
| 16 | [`growth-ugc-outreach-automation`](./skills/growth-ugc-outreach-automation/SKILL.md) | `1.0.0` | Scheduled Maps/Web discovery -> live mobile/desktop DOM audit -> `gemini-decision-2` zero-token triage -> parallel `/swarm` custom demo/media generation -> draft-only approval gate |

---

## Local Verification & Automated Test Suite

Run the zero-dependency verifier and the security/installer test suite locally before opening a pull request:

```bash
python scripts/verify_repo.py
python -m unittest discover -s tests -v
```

## Contributing, Security & Changelog

See **[CONTRIBUTING.md](./CONTRIBUTING.md)** for skill authoring conventions, **[SECURITY.md](./SECURITY.md)** for our zero-telemetry trust guarantees, **[docs/IMPLEMENTATION_PLAN.md](./docs/IMPLEMENTATION_PLAN.md)** for system design, and **[CHANGELOG.md](./CHANGELOG.md)** for release history.

## License

[MIT](./LICENSE) © 2026 Umit Tunc
