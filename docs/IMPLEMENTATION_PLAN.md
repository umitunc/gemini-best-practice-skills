# Implementation Plan: One-Step Antigravity Plugin Setup & User-Trust Verification (`v1.2.0`)

This document specifies the architecture, security invariants, installer design, and automated verification suite that make **`gemini-best-practice-skills`** a zero-friction, high-trust native **Google Antigravity Plugin** and universal `SKILL.md` bundle.

---

## 1. Design Goals & Non-Negotiable Invariants

1. **Zero-Warning Official Plugin Compliance:** Pass `agy plugin validate . --strict` with **0 errors and 0 warnings** by aligning every `skills/<name>/SKILL.md` directory name 1-to-1 with its YAML `name` identifier and scoping plugin rules cleanly under `rules/AGENTS.md` (with `.agents/rules/AGENTS.md` for repository-local workspace sessions).
2. **True One-Step Cross-Platform Setup:** Enable single-command installation and upgrades on Windows PowerShell (`install.ps1`), macOS/Linux (`install.sh`), Antigravity CLI (`agy plugin install`), Gemini CLI (`gemini skills install`), and universal `npx skills@latest add`.
3. **Config & Data Safety:** Never hand-edit `~/.gemini/config/config.json` (which stores user permissions and IDE state). Never overwrite a non-empty `~/.gemini/GEMINI.md` without creating a timestamped backup first.
4. **Verifiable User Trust (Zero Telemetry / Zero Network Hooks):** Prove via deterministic AST static analysis and runtime tests that lifecycle hooks (`scripts/hook_guard.py`) perform **zero network calls, zero file writes, zero subprocess spawns, and zero secret reads**.

---

## 2. End-to-End Architecture

```mermaid
flowchart TD
    U["Developer / Team Machine"] --> W["Windows: irm .../install.ps1 | iex"]
    U --> X["macOS & Linux: curl -fsSL .../install.sh | bash"]
    U --> A["CLI Native: agy plugin install / npx skills add"]

    W & X & A --> M["Safe Installer Pipeline"]
    M -->|"Preflight & Backup"| S1["Preserve config.json; backup non-empty GEMINI.md before opt-in update"]
    M -->|"Atomic Sync"| S2["~/.gemini/config/plugins/gemini-best-practice-skills"]
    M -->|"Post-Install Gate"| S3["Run scripts/verify_repo.py + agy plugin validate --strict"]

    S2 --> CI["Automated User-Trust Test Matrix (Ubuntu / Windows / macOS)"]
    CI --> T1["test_security_and_trust.py (AST Zero-Network & Secret Audit)"]
    CI --> T2["test_hook_guard.py (Protojson Contract, Deny/Ask Gates & Fail-Open Resilience)"]
    CI --> T3["test_constitution_and_manifest.py (SemVer, <=60-Line Law & Broken-Link Check)"]
    CI --> T4["test_installer.py (Temp-Home Install, Idempotency, Dry-Run & Clean Uninstall)"]
```

---

## 3. Work Breakdown & Verification Matrix

| Slice | Deliverables | Automated Proof |
| :--- | :--- | :--- |
| **1. Strict Plugin Layout** | Rename `skills/<name>/` directories to match YAML `name:` fields; move root plugin rule to `rules/AGENTS.md` + `.agents/rules/AGENTS.md`; make `hooks.json` cross-platform (`python` / `python3`). | `agy plugin validate . --strict --json` exits `0` with `findings: []`. |
| **2. One-Step Installers** | Root `install.ps1`, `install.sh`, and `scripts/install_plugin.py` supporting `--dry-run`, `--uninstall`, `--with-global-constitution`, and automatic `agy` CLI integration. | `python -m unittest tests/test_installer.py` + CI shell dry-run smoke steps. |
| **3. User-Trust Test Suite** | Zero-dependency `unittest` suite under `tests/` (`test_security_and_trust.py`, `test_hook_guard.py`, `test_constitution_and_manifest.py`, `test_installer.py`) + `SECURITY.md`. | `python -m unittest discover -s tests -v` passes 100% across Python 3.10–3.13. |
| **4. Multi-OS CI & Release** | `.github/workflows/verify.yml` running across `ubuntu-latest`, `windows-latest`, and `macos-latest`; live CI status badge in `README.md`; SemVer `v1.2.0` release. | GitHub Actions green matrix run on `main`. |
