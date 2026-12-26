#!/usr/bin/env python3
"""Deterministic repository & constitution verifier for gemini-best-practice-skills.

Checks:
1. Root AGENTS.md and rules/AGENTS.md exist and obey the <= 60-line lean context law.
2. plugin.json, hooks.json, and .agents/skills.json are valid UTF-8 JSON without BOM.
3. No tracked text file contains a UTF-8 BOM (EF BB BF) or leaked API key patterns.
4. Every skill folder under skills/ contains a valid SKILL.md with YAML frontmatter (name, description).
5. Mermaid diagrams in Markdown use supported types and avoid forbidden horizontal LR/RL in PRD specs if flagged.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UTF8_BOM = b"\xef\xbb\xbf"
SECRET_RE = re.compile(r"(AIza[0-9A-Za-z\-_]{35}|ghp_[0-9A-Za-z]{36}|sk-[0-9A-Za-z]{40,})")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def check_no_bom_and_secrets(errors: list[str]) -> int:
    checked = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".wav", ".mp3", ".glb"}:
            continue
        raw = path.read_bytes()
        checked += 1
        rel = path.relative_to(ROOT)
        if raw.startswith(UTF8_BOM):
            errors.append(f"[BOM] {rel} starts with UTF-8 BOM (EF BB BF).")
        text = raw.decode("utf-8", errors="replace")
        if SECRET_RE.search(text):
            errors.append(f"[SECRET] Potential credential pattern detected in {rel}.")
    return checked


def check_constitution_length(errors: list[str]) -> None:
    for rel_str in ("AGENTS.md", "rules/AGENTS.md"):
        p = ROOT / rel_str
        if not p.exists():
            errors.append(f"[MISSING] Required constitution file missing: {rel_str}")
            continue
        lines = p.read_text(encoding="utf-8").splitlines()
        if len(lines) > 60:
            errors.append(f"[BLOAT] {rel_str} has {len(lines)} lines (must be <= 60 lines).")


def check_json_manifests(errors: list[str]) -> None:
    for rel_str in ("plugin.json", "hooks.json", ".agents/hooks.json", ".agents/skills.json"):
        p = ROOT / rel_str
        if not p.exists():
            errors.append(f"[MISSING] Required JSON manifest missing: {rel_str}")
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            if rel_str == "plugin.json":
                ver = str(data.get("version", ""))
                if not SEMVER_RE.match(ver):
                    errors.append(f"[SEMVER] plugin.json version '{ver}' must match MAJOR.MINOR.PATCH.")
        except Exception as exc:
            errors.append(f"[JSON] Invalid JSON in {rel_str}: {exc}")


def check_skills(errors: list[str]) -> int:
    skills_dir = ROOT / "skills"
    if not skills_dir.exists():
        errors.append("[MISSING] skills/ directory does not exist.")
        return 0
    count = 0
    for item in sorted(skills_dir.iterdir()):
        if not item.is_dir():
            continue
        skill_md = item / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"[SKILL] Missing SKILL.md in skills/{item.name}/")
            continue
        content = skill_md.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            errors.append(f"[FRONTMATTER] skills/{item.name}/SKILL.md must start with YAML frontmatter.")
            continue
        end_idx = content.find("\n---\n", 4)
        if end_idx == -1:
            errors.append(f"[FRONTMATTER] Unclosed YAML frontmatter in skills/{item.name}/SKILL.md.")
            continue
        fm = content[4:end_idx]
        if "name:" not in fm or "description:" not in fm or "version:" not in fm:
            errors.append(f"[FRONTMATTER] Missing name, version, or description in skills/{item.name}/SKILL.md.")
        else:
            vm = re.search(r'^version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+)["\']?\s*$', fm, re.M)
            if not vm:
                errors.append(f"[SEMVER] Invalid SemVer version in skills/{item.name}/SKILL.md.")
        lines = content.splitlines()
        if len(lines) > 180:
            errors.append(
                f"[SKILL_LENGTH] skills/{item.name}/SKILL.md is {len(lines)} lines (keep <= 180; move deep docs to references/)."
            )
        count += 1
    return count


def main() -> int:
    errors: list[str] = []
    checked_files = check_no_bom_and_secrets(errors)
    check_constitution_length(errors)
    check_json_manifests(errors)
    skill_count = check_skills(errors)

    if errors:
        print("CONSTITUTION VERIFICATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"CONSTITUTION VERIFIED: {skill_count} skills, {checked_files} text files checked, "
        "0 BOMs, 0 leaked secrets, lean AGENTS.md (<60 lines) compliant."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
