# Changelog

All notable changes to **`gemini-best-practice-skills`** are documented in this file.
This repository follows [Semantic Versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`). Every `SKILL.md` carries an explicit `version` field in its YAML frontmatter validated by `scripts/verify_repo.py`.

---

## [1.1.0] - 2026-12-26

### Added
- **Skill `17-remotion-reels-broadcast-storytelling` (`v1.1.0`):** Dedicated 9:16 Reels/Shorts broadcast craft skill covering:
  - Anti-Slide-Deck Law (4-layer broadcast stack vs sterile dashboard cards).
  - 1.3-second In-Media-Res Hook architecture (5 proven high-retention archetypes).
  - 2-second Pattern-Interrupt pacing and Open-Loop 4-act storytelling (`35–55s` sweet spot).
  - Multi-pose 2D animated mascot rigging (`shocked`, `explaining`, `pointing`, `celebrate`) with 30fps RMS `audioEnv` motion/lip-sync and 9:16 safe-zone rules.
  - Pre-render visual QA verification loop (`tsc --noEmit`, multi-frame `remotion still` review, `-14 LUFS / -1.0 dBTP`).
- **Explicit SemVer Across All Skills & Manifest:** Added `version` YAML frontmatter field to all 17 `SKILL.md` files (`01`–`12`, `14`–`16` at `1.0.0`; `13` and `17` at `1.1.0`) and bumped `plugin.json` to `1.1.0`.
- **Deterministic SemVer Guard in `scripts/verify_repo.py`:** Validates strict `^\d+\.\d+\.\d+$` SemVer formatting in `plugin.json` and every `skills/*/SKILL.md`.

### Changed
- **Skill `13-video-production-motion-pipeline` (`1.0.0` → `1.1.0`):** Added Section 3 bridging Locked-Keyframe AI video workflows to programmatic Remotion 9:16 broadcast storytelling (`17-remotion-reels-broadcast-storytelling`).
- Updated `README.md` and `FIHRIST.md` to index 17 skills and document SemVer release discipline.

---

## [1.0.0] - 2026-12-25

### Added
- Initial lean `<60`-line `AGENTS.md` constitution, `CONSTITUTION.md`, `FIHRIST.md`, deterministic safety hooks (`hooks.json`, `scripts/hook_guard.py`), and `scripts/verify_repo.py`.
- 16 progressive-disclosure production skills (`01`–`16`) spanning model routing, `gemini-decision-2`, multi-agent swarms, engineering spine, surgical refactoring, fullstack/mobile/remote ops, UI/motion craft, game/VR (`Genie 4`), 3D/CAD/WebGPU, hybrid music (`Lyria 4` + `Demucs`), TTS/Live AV, video (`Omni 1.2 Flash`), visual art/decoupage (`Nano Banana 3` + `ComfyUI`), deep research/RAG, and growth automation.
