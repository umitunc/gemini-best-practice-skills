#!/usr/bin/env python3
"""Deterministic repository, plugin manifest & user-trust verifier for gemini-best-practice-skills.

Checks:
1. Constitution files (rules/AGENTS.md, .agents/rules/AGENTS.md, templates/*) exist and stay <= 60 lines.
2. plugin.json obeys the strict Antigravity Plugin manifest schema, valid SemVer, and existing relative logo.
3. hooks.json, .agents/hooks.json, and .agents/skills.json are valid UTF-8 JSON without BOM.
4. No text file contains a UTF-8 BOM (EF BB BF), replacement/control chars, or leaked credential patterns.
5. Every skill folder under skills/<name>/ matches its SKILL.md YAML `name:` 1-to-1, carries SemVer `version:`, and stays <= 180 lines.
6. Every relative Markdown file link across repository docs and SKILL.md files resolves to an existing target on disk.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
UTF8_BOM = b"\xef\xbb\xbf"
SECRET_RE = re.compile(r"(AIza[0-9A-Za-z\-_]{35}|ghp_[0-9A-Za-z]{36}|sk-[0-9A-Za-z]{40,})")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
BINARY_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".wav", ".mp3", ".glb", ".ico"}
ALLOWED_PLUGIN_FIELDS = {
    "name",
    "displayName",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "logo",
    "suggestedPrompts",
    "disabled",
}


def check_no_bom_secrets_or_corruption(root: Path, errors: list[str]) -> int:
    checked = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() in BINARY_EXTS:
            continue
        raw = path.read_bytes()
        checked += 1
        rel = path.relative_to(root)
        if raw.startswith(UTF8_BOM):
            errors.append(f"[BOM] {rel} starts with UTF-8 BOM (EF BB BF).")
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"[UTF8] {rel} is not valid UTF-8: {exc}")
            continue
        if "\ufffd" in text or "\x0b" in text:
            errors.append(f"[CORRUPTION] {rel} contains replacement or vertical-tab control characters.")
        if SECRET_RE.search(text):
            errors.append(f"[SECRET] Potential credential pattern detected in {rel}.")
        if path.suffix.lower() == ".svg":
            try:
                ET.fromstring(text)
            except ET.ParseError as exc:
                errors.append(f"[SVG_XML] {rel} is not valid XML: {exc}")
    return checked


def check_constitution_length(root: Path, errors: list[str]) -> None:
    required_files = [
        "rules/AGENTS.md",
        "templates/GLOBAL_GEMINI_MD_TEMPLATE.md",
        "templates/AGENTS_MD_TEMPLATE.md",
    ]
    if (root / ".agents").exists():
        required_files.append(".agents/rules/AGENTS.md")

    for rel_str in required_files:
        p = root / rel_str
        if not p.exists():
            errors.append(f"[MISSING] Required constitution file missing: {rel_str}")
            continue
        lines = p.read_text(encoding="utf-8").splitlines()
        if len(lines) > 60:
            errors.append(f"[BLOAT] {rel_str} has {len(lines)} lines (must be <= 60 lines).")

    if (root / "AGENTS.md").exists() and (root / "plugin.json").exists():
        errors.append(
            "[STRICT_PLUGIN] Root AGENTS.md triggers `agy plugin validate --strict` warning; keep rules in rules/AGENTS.md."
        )


def check_json_manifests(root: Path, errors: list[str]) -> None:
    manifests = ["plugin.json", "hooks.json"]
    if (root / ".agents").exists():
        manifests.extend([".agents/hooks.json", ".agents/skills.json"])

    for rel_str in manifests:
        p = root / rel_str
        if not p.exists():
            errors.append(f"[MISSING] Required JSON manifest missing: {rel_str}")
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"[JSON] Invalid JSON in {rel_str}: {exc}")
            continue

        if rel_str == "plugin.json":
            unknown = set(data.keys()) - ALLOWED_PLUGIN_FIELDS
            if unknown:
                errors.append(f"[PLUGIN_SCHEMA] Unknown top-level plugin.json fields: {sorted(unknown)}")
            ver = str(data.get("version", ""))
            if not SEMVER_RE.match(ver):
                errors.append(f"[SEMVER] plugin.json version '{ver}' must match MAJOR.MINOR.PATCH.")
            else:
                badge_path = root / "assets" / "badges" / "badges-row.svg"
                if badge_path.is_file() and f">{ver}<" not in badge_path.read_text(encoding="utf-8"):
                    errors.append(
                        f"[VERSION_DRIFT] assets/badges/badges-row.svg is out of sync with plugin.json v{ver}. Run `python scripts/sync_badges.py`."
                    )
            logo = data.get("logo")
            if logo:
                if str(logo).startswith(("http://", "https://", "/")):
                    errors.append(f"[PLUGIN_LOGO] plugin.json logo '{logo}' must be a relative bundle path.")
                elif not (root / str(logo)).is_file():
                    errors.append(f"[PLUGIN_LOGO] plugin.json logo file missing: {logo}")
            prompts = data.get("suggestedPrompts", [])
            if not isinstance(prompts, list) or len(prompts) > 3 or any(not str(x).strip() for x in prompts):
                errors.append("[PLUGIN_PROMPTS] suggestedPrompts must be a list of 1..3 non-empty strings.")


def check_skills(root: Path, errors: list[str]) -> int:
    skills_dir = root / "skills"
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
        nm = re.search(r'^name:\s*["\']?([a-z0-9\-]+)["\']?\s*$', fm, re.M)
        vm = re.search(r'^version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+)["\']?\s*$', fm, re.M)
        has_desc = bool(re.search(r"^description:\s*\S+", fm, re.M))
        if not nm or not vm or not has_desc:
            errors.append(f"[FRONTMATTER] Missing valid name, SemVer version, or description in skills/{item.name}/SKILL.md.")
        elif nm.group(1) != item.name:
            errors.append(
                f"[SKILL_NAME_MISMATCH] skills/{item.name}/SKILL.md frontmatter name '{nm.group(1)}' must match folder '{item.name}'."
            )
        lines = content.splitlines()
        if len(lines) > 180:
            errors.append(
                f"[SKILL_LENGTH] skills/{item.name}/SKILL.md is {len(lines)} lines (keep <= 180; move deep docs to references/)."
            )
        count += 1
    return count


def check_markdown_links(root: Path, errors: list[str]) -> int:
    link_count = 0
    for md_path in sorted(root.rglob("*.md")):
        if ".git" in md_path.parts:
            continue
        text = md_path.read_text(encoding="utf-8")
        # Strip fenced code blocks before scanning links so example snippets don't trigger false positives
        stripped = re.sub(r"```[\s\S]*?```", "", text)
        for match in MD_LINK_RE.finditer(stripped):
            raw_target = match.group(1).strip().split()[0]
            if raw_target.startswith(("http://", "https://", "mailto:", "#", "customization://", "file://", "sidecar://")):
                continue
            clean_target = raw_target.split("#", 1)[0]
            if not clean_target:
                continue
            link_count += 1
            resolved = (md_path.parent / clean_target).resolve()
            if not resolved.exists():
                rel_md = md_path.relative_to(root)
                errors.append(f"[BROKEN_LINK] {rel_md} links to missing path '{raw_target}'.")
    return link_count


def verify_repository(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    checked_files = check_no_bom_secrets_or_corruption(root, errors)
    check_constitution_length(root, errors)
    check_json_manifests(root, errors)
    skill_count = check_skills(root, errors)
    link_count = check_markdown_links(root, errors)
    stats = {"files": checked_files, "skills": skill_count, "links": link_count}
    return errors, stats


def main() -> int:
    errors, stats = verify_repository(ROOT)
    if errors:
        print("CONSTITUTION VERIFICATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"CONSTITUTION VERIFIED: {stats['skills']} skills, {stats['files']} text files, "
        f"{stats['links']} internal links checked, 0 BOMs, 0 leaked secrets, strict plugin layout compliant."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
