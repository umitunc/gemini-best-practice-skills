# Changelog

All notable changes to **`gemini-best-practice-skills`** are documented in this file.
This repository follows [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`). Every `SKILL.md` carries an explicit `version` field in its YAML frontmatter validated by `scripts/verify_repo.py`.

---

## [1.2.0] - 2026-12-26

### Added
- **One-Step Cross-Platform Plugin Installers (`install.ps1`, `install.sh`, `scripts/install_plugin.py`):**
  - Single-command remote and local setup for Windows PowerShell (`irm .../install.ps1 | iex`) and macOS/Linux (`curl -fsSL .../install.sh | bash`).
  - Atomic staging directory swaps, `--dry-run`, `--uninstall`, and `--with-global-constitution` (with automatic timestamped `.bak` backups of existing `~/.gemini/GEMINI.md` files and zero edits to `~/.gemini/config/config.json`).
- **User-Trust & Security Test Suite (`tests/`) + `SECURITY.md` + `docs/IMPLEMENTATION_PLAN.md`:**
  - `tests/test_security_and_trust.py`: AST static proof that `scripts/hook_guard.py` imports only `{json, re, sys}` and makes zero network, file-write, `subprocess`, or `eval` calls.
  - `tests/test_hook_guard.py`: Runtime `protojson` contract, destructive command blocking (`deny`), SSH mutation confirmation (`ask`), UTF-8 BOM handling, and 200 KB fuzzing fail-open tests.
  - `tests/test_constitution_and_manifest.py`: Positive and negative tests for BOM detection, `<60`-line rule limits, SemVer validation, folder-to-name parity, and relative Markdown link integrity.
  - `tests/test_installer.py`: Isolated temporary-home integration tests covering `--dry-run`, fresh install, upgrade idempotency, `.bak` backup creation, and clean `--uninstall`.
- **3-OS GitHub Actions CI Matrix (`.github/workflows/verify.yml`):** Automated verification, unit tests, and native Bash/PowerShell installer smoke tests on `ubuntu-latest`, `windows-latest`, and `macos-latest`.

### Changed
- **Zero-Warning Official `agy plugin validate --strict` Layout:**
  - Renamed all 17 skill folders under `skills/<name>/` to match their YAML `name` identifiers 1-to-1 (`findings: []`, exit code `0`).
  - Consolidated plugin rules into `rules/AGENTS.md` (with `.agents/rules/AGENTS.md` for workspace sessions and `templates/AGENTS_MD_TEMPLATE.md` for project bootstrapping).
  - Updated `hooks.json` command (`python scripts/hook_guard.py || python3 scripts/hook_guard.py`) for cross-platform Windows `cmd /c` and Unix `sh -c` compatibility.
  - Upgraded `scripts/verify_repo.py` with strict `plugin.json` field validation, `folder == frontmatter.name` enforcement, and a repository-wide relative Markdown link checker.

---

## [1.1.0] - 2026-12-26

### Added
- **Skill `remotion-reels-broadcast-storytelling` (`v1.1.0`):** Dedicated 9:16 Reels/Shorts broadcast craft skill covering:
  - Anti-Slide-Deck Law (4-layer broadcast stack vs sterile dashboard cards).
  - 1.3-second In-Media-Res Hook architecture (5 proven high-retention archetypes).
  - 2-second Pattern-Interrupt pacing and Open-Loop 4-act storytelling (`35–55s` sweet spot).
  - Multi-pose 2D animated mascot rigging (`shocked`, `explaining`, `pointing`, `celebrate`) with 30fps RMS `audioEnv` motion/lip-sync and 9:16 safe-zone rules.
  - Pre-render visual QA verification loop (`tsc --noEmit`, multi-frame `remotion still` review, `-14 LUFS / -1.0 dBTP`).
- **Explicit SemVer Across All Skills & Manifest:** Added `version` YAML frontmatter field to all 17 `SKILL.md` files (`01`–`12`, `14`–`16` at `1.0.0`; `13` and `17` at `1.1.0`) and bumped `plugin.json` to `1.1.0`.
- **Deterministic SemVer Guard in `scripts/verify_repo.py`:** Validates strict `^\d+\.\d+\.\d+$` SemVer formatting in `plugin.json` and every `skills/*/SKILL.md`.

### Changed
- **Skill `video-production-motion-pipeline` (`1.0.0` → `1.1.0`):** Added Section 3 bridging Locked-Keyframe AI video workflows to programmatic Remotion 9:16 broadcast storytelling (`remotion-reels-broadcast-storytelling`).
- Updated `README.md` and `PLAYBOOK.md` to index 17 skills, document SemVer release discipline, and standardize the entire repository in English.

---

## [1.0.0] - 2026-12-25

### Added
- Initial lean `<60`-line `AGENTS.md` constitution, `CONSTITUTION.md`, `PLAYBOOK.md`, deterministic safety hooks (`hooks.json`, `scripts/hook_guard.py`), and `scripts/verify_repo.py`.
- 16 progressive-disclosure production skills spanning model routing, `gemini-decision-2`, multi-agent swarms, engineering spine, surgical refactoring, fullstack/mobile/remote ops, UI/motion craft, game/VR (`Genie 4`), 3D/CAD/WebGPU, hybrid music (`Lyria 4` + `Demucs`), TTS/Live AV, video (`Omni 1.2 Flash`), visual art/decoupage (`Nano Banana 3` + `ComfyUI`), deep research/RAG, and growth automation.
