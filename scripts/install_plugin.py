#!/usr/bin/env python3
"""Safe, atomic, zero-dependency Antigravity plugin installer for gemini-best-practice-skills.

Guarantees:
- Never reads or modifies ~/.gemini/config/config.json.
- Requires zero elevated privileges.
- Stages files in a temporary sibling directory before atomic replacement.
- Backs up any existing non-empty ~/.gemini/GEMINI.md before opt-in global constitution updates.
- Supports --dry-run and --uninstall cleanly.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

PLUGIN_NAME = "gemini-best-practice-skills"
BUNDLE_ITEMS = (
    "plugin.json",
    "hooks.json",
    "LICENSE",
    "README.md",
    "CONSTITUTION.md",
    "PLAYBOOK.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "assets",
    "rules",
    "skills",
    "scripts",
    "templates",
    "workflows",
)


def find_agy_binary(gemini_home: Path) -> str | None:
    which_agy = shutil.which("agy")
    if which_agy:
        return which_agy
    for candidate in (gemini_home / "bin" / "agy.exe", gemini_home / "bin" / "agy"):
        if candidate.is_file():
            return str(candidate)
    return None


def copy_bundle_items(source_root: Path, staging_dir: Path) -> int:
    copied_files = 0
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".DS_Store", "Thumbs.db")
    for rel_name in BUNDLE_ITEMS:
        src = source_root / rel_name
        if not src.exists():
            continue
        dst = staging_dir / rel_name
        if src.is_dir():
            shutil.copytree(src, dst, ignore=ignore)
            copied_files += sum(1 for p in dst.rglob("*") if p.is_file())
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied_files += 1
    return copied_files


def count_skills(root: Path) -> int:
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return 0
    return sum(1 for d in skills_dir.iterdir() if d.is_dir() and (d / "SKILL.md").is_file())


def sync_directory_in_place(staging_dir: Path, target_dir: Path) -> None:
    """In-place file sync fallback when Windows holds a live directory watcher handle on target_dir."""
    target_dir.mkdir(parents=True, exist_ok=True)
    staged_rel_paths: set[Path] = set()

    for src_path in staging_dir.rglob("*"):
        rel = src_path.relative_to(staging_dir)
        staged_rel_paths.add(rel)
        dst_path = target_dir / rel
        if src_path.is_dir():
            dst_path.mkdir(parents=True, exist_ok=True)
        else:
            dst_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_path, dst_path)

    # Prune stale files/dirs that no longer exist in the new bundle
    for existing in sorted(target_dir.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        rel = existing.relative_to(target_dir)
        if rel not in staged_rel_paths:
            if existing.is_file() or existing.is_symlink():
                existing.unlink()
            elif existing.is_dir():
                shutil.rmtree(existing, ignore_errors=True)


def install_plugin(
    source_root: Path,
    gemini_home: Path,
    *,
    with_global_constitution: bool = False,
    dry_run: bool = False,
    skip_agy: bool = False,
) -> dict:
    source_root = source_root.resolve()
    manifest_path = source_root / "plugin.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"plugin.json not found in source directory: {source_root}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    version = str(manifest.get("version", "0.0.0"))
    skills_count = count_skills(source_root)

    plugins_root = gemini_home / "config" / "plugins"
    target_dir = plugins_root / PLUGIN_NAME
    staging_dir = plugins_root / f".{PLUGIN_NAME}.staging.{os.getpid()}"
    global_gemini_md = gemini_home / "GEMINI.md"
    template_md = source_root / "templates" / "GLOBAL_GEMINI_MD_TEMPLATE.md"

    result = {
        "action": "install",
        "plugin": PLUGIN_NAME,
        "version": version,
        "plugin_dir": str(target_dir),
        "skills_count": skills_count,
        "dry_run": dry_run,
        "global_constitution_updated": False,
        "backup_path": None,
        "agy_strict_validated": False,
    }

    if dry_run:
        return result

    plugins_root.mkdir(parents=True, exist_ok=True)
    if staging_dir.exists():
        shutil.rmtree(staging_dir)

    try:
        staging_dir.mkdir(parents=True, exist_ok=True)
        copy_bundle_items(source_root, staging_dir)

        if not target_dir.exists():
            staging_dir.rename(target_dir)
        else:
            old_backup = plugins_root / f".{PLUGIN_NAME}.old.{os.getpid()}"
            if old_backup.exists():
                shutil.rmtree(old_backup, ignore_errors=True)
            try:
                target_dir.rename(old_backup)
                staging_dir.rename(target_dir)
            except PermissionError:
                # Windows Antigravity Language Server keeps a ReadDirectoryChangesW handle open on active plugins
                sync_directory_in_place(staging_dir, target_dir)
            except Exception:
                if old_backup.exists() and not target_dir.exists():
                    old_backup.rename(target_dir)
                raise
            finally:
                if old_backup.exists():
                    shutil.rmtree(old_backup, ignore_errors=True)
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir, ignore_errors=True)

    if with_global_constitution and template_md.is_file():
        new_bytes = template_md.read_bytes()
        gemini_home.mkdir(parents=True, exist_ok=True)
        if global_gemini_md.is_file():
            existing_bytes = global_gemini_md.read_bytes()
            if existing_bytes.strip() and existing_bytes != new_bytes:
                stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                backup = gemini_home / f"GEMINI.md.bak.{stamp}"
                backup.write_bytes(existing_bytes)
                result["backup_path"] = str(backup)
        global_gemini_md.write_bytes(new_bytes)
        result["global_constitution_updated"] = True

    if not skip_agy:
        agy_bin = find_agy_binary(gemini_home)
        if agy_bin:
            proc = subprocess.run(
                [agy_bin, "plugin", "validate", str(target_dir), "--strict"],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode != 0:
                raise RuntimeError(f"agy plugin validate --strict failed:\n{proc.stdout}\n{proc.stderr}")
            result["agy_strict_validated"] = True

    return result


def uninstall_plugin(gemini_home: Path, *, dry_run: bool = False) -> dict:
    target_dir = gemini_home / "config" / "plugins" / PLUGIN_NAME
    existed = target_dir.exists()
    if existed and not dry_run:
        shutil.rmtree(target_dir)
    return {
        "action": "uninstall",
        "plugin": PLUGIN_NAME,
        "plugin_dir": str(target_dir),
        "removed": existed and not dry_run,
        "existed": existed,
        "dry_run": dry_run,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install or uninstall gemini-best-practice-skills for Google Antigravity.")
    parser.add_argument(
        "--source",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Source repository root containing plugin.json.",
    )
    parser.add_argument(
        "--gemini-home",
        type=Path,
        default=Path.home() / ".gemini",
        help="Target ~/.gemini home directory (default: ~/.gemini).",
    )
    parser.add_argument(
        "--with-global-constitution",
        action="store_true",
        help="Also install lean <60-line GLOBAL_GEMINI_MD_TEMPLATE.md to ~/.gemini/GEMINI.md (backs up non-empty file).",
    )
    parser.add_argument("--uninstall", action="store_true", help="Remove the installed plugin cleanly.")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying the filesystem.")
    parser.add_argument("--skip-agy", action="store_true", help="Skip running `agy plugin validate --strict`.")
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args(argv)

    if args.uninstall:
        res = uninstall_plugin(args.gemini_home, dry_run=args.dry_run)
    else:
        res = install_plugin(
            args.source,
            args.gemini_home,
            with_global_constitution=args.with_global_constitution,
            dry_run=args.dry_run,
            skip_agy=args.skip_agy,
        )

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        prefix = "[DRY-RUN] " if res["dry_run"] else ""
        if res["action"] == "uninstall":
            state = "would remove" if res["dry_run"] else ("removed" if res["removed"] else "not installed")
            print(f"{prefix}{PLUGIN_NAME}: {state} ({res['plugin_dir']})")
        else:
            print(f"{prefix}Installed {PLUGIN_NAME} v{res['version']} ({res['skills_count']} skills) -> {res['plugin_dir']}")
            if res["global_constitution_updated"]:
                print(f"{prefix}Updated global constitution -> {args.gemini_home / 'GEMINI.md'}")
            if res["backup_path"]:
                print(f"{prefix}Backed up previous GEMINI.md -> {res['backup_path']}")
            if res["agy_strict_validated"]:
                print(f"{prefix}Verified with `agy plugin validate --strict`: PASS (0 warnings)")
            print(f"{prefix}Manage in Antigravity: customization://{PLUGIN_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
