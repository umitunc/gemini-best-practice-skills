# Contributing to `gemini-best-practice-skills`

Thank you for helping improve this open-source constitution and Google Antigravity plugin library.

## Core Standards

1. **English Only:** All documentation, `SKILL.md` files, comments, commit messages, and diagrams must be written in clear, concise English.
2. **UTF-8 Without BOM:** Save every text, JSON, YAML, Python, Shell, PowerShell, and Markdown file as UTF-8 without a byte order mark.
3. **Lean Context Law:** [`rules/AGENTS.md`](./rules/AGENTS.md), [`.agents/rules/AGENTS.md`](./.agents/rules/AGENTS.md), and [`templates/GLOBAL_GEMINI_MD_TEMPLATE.md`](./templates/GLOBAL_GEMINI_MD_TEMPLATE.md) must stay at or below **60 lines**. Move deep procedural guides into `skills/<kebab-case-name>/SKILL.md` (at or below **180 lines**) and long lookup tables into `references/`.
4. **Strict Plugin Folder Naming & SemVer (`MAJOR.MINOR.PATCH`):** Every skill directory under `skills/<name>/` **must match** its YAML frontmatter `name` field 1-to-1 (required by `agy plugin validate --strict`), and include `version` and `description`:
   ```yaml
   ---
   name: my-new-skill
   version: "1.0.0"
   description: One-sentence description explaining what this skill does and when an agent should load it.
   ---
   ```
5. **Zero-Telemetry Hooks & No Secrets:** Lifecycle hooks (`scripts/hook_guard.py`) must remain 100% offline stdlib-only (`json`, `re`, `sys`). Never commit API keys, tokens, or deprecated Gemini `1.5/2.0/2.5` SDK patterns.

## Adding or Updating a Skill

1. Create a directory under `skills/<kebab-case-name>/` containing `SKILL.md` (plus optional `references/` and `scripts/` subdirectories).
2. Add the new skill to the categorized index in [`README.md`](./README.md) and [`PLAYBOOK.md`](./PLAYBOOK.md).
3. Bump [`plugin.json`](./plugin.json) version appropriately and record the change in [`CHANGELOG.md`](./CHANGELOG.md).
4. Run the deterministic verifier, unit test suite, and (if installed) Antigravity's strict plugin validator before opening a pull request:
   ```bash
   python scripts/verify_repo.py
   python -m unittest discover -s tests -v
   agy plugin validate . --strict
   ```
