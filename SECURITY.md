# Security Policy & User Trust Architecture (`SECURITY.md`)

Installing an AI agent plugin—especially one that registers lifecycle hooks (`hooks.json`) and helper scripts—requires high transparency and verifiable safety guarantees. This document details the trust model of **`gemini-best-practice-skills`** and how every guarantee is continuously enforced in CI.

---

## 1. Core Security Guarantees

| Guarantee | Enforcement Mechanism | Verified By |
| :--- | :--- | :--- |
| **Zero Network / Zero Telemetry in Hooks** | `scripts/hook_guard.py` imports **only** Python stdlib (`json`, `re`, `sys`). Network, HTTP, socket, subprocess, `eval`/`exec`, and filesystem write calls are banned. | `tests/test_security_and_trust.py` (AST static inspection) |
| **Zero Credential Access or Leaks** | Hooks and installers never read environment API keys (`GEMINI_API_KEY`, `GITHUB_TOKEN`, `.env`, SSH keys), and repository files are scanned for credential patterns on every commit. | `scripts/verify_repo.py` & `tests/test_security_and_trust.py` |
| **Fail-Open Hook Resilience** | If `scripts/hook_guard.py` receives malformed input, unexpected encodings (including UTF-8 BOM), or empty stdin, it exits `0` with `{"decision": "allow"}` so it never deadlocks your editor. | `tests/test_hook_guard.py` |
| **Non-Destructive Installation** | `install.ps1`, `install.sh`, and `scripts/install_plugin.py` **never** modify `~/.gemini/config/config.json`, require zero elevated (`sudo`/Admin) privileges, support `--dry-run`, and create timestamped `.bak` backups before updating `~/.gemini/GEMINI.md` when opted in. | `tests/test_installer.py` |
| **UTF-8 No-BOM & Strict Schema Integrity** | Every JSON manifest, Markdown rule, and `SKILL.md` frontmatter block is validated for UTF-8 without BOM, SemVer compliance, and valid internal links across Linux, macOS, and Windows. | `.github/workflows/verify.yml` (3-OS CI matrix) |

---

## 2. Inspect-Before-Install Workflow

While one-line installers (`irm .../install.ps1 | iex` and `curl -fsSL .../install.sh | bash`) are provided for convenience, security-conscious users and enterprise teams are encouraged to inspect and dry-run first:

### macOS / Linux
```bash
curl -fsSL https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.sh -o install.sh
less install.sh
bash install.sh --dry-run
bash install.sh
```

### Windows (PowerShell)
```powershell
Invoke-WebRequest https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.ps1 -OutFile install.ps1
Get-Content .\install.ps1
.\install.ps1 -DryRun
.\install.ps1
```

---

## 3. Running the Local Trust & Security Audit Yourself

Clone the repository and execute the zero-dependency verification and security test suite locally using Python 3.9+:

```bash
python scripts/verify_repo.py
python -m unittest discover -s tests -v
```

If Antigravity CLI (`agy`) is installed, also run the official strict plugin validator:

```bash
agy plugin validate . --strict
```

---

## 4. Reporting a Vulnerability

If you discover a security issue, bypass in `scripts/hook_guard.py`, or installer edge case:
1. Please **do not** post active exploit payloads in public issues if they put users at risk.
2. Report via [GitHub Security Advisories](https://github.com/umitunc/gemini-best-practice-skills/security/advisories/new) or open a minimal reproduction report on the repository issue tracker for non-sensitive hardening improvements.
