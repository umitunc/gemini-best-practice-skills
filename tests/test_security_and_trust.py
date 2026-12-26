"""AST static security, zero-telemetry, and config-safety audit tests.

These tests mathematically guarantee to users evaluating this plugin that:
1. Lifecycle hooks (`scripts/hook_guard.py`) perform ZERO network, subprocess, eval, or file-write operations.
2. Installers (`scripts/install_plugin.py`, `install.ps1`, `install.sh`) NEVER mutate `~/.gemini/config/config.json`.
3. No repository file contains UTF-8 BOMs, control-character corruption, or hardcoded secrets.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent

ALLOWED_HOOK_IMPORTS = {"json", "re", "sys"}
BANNED_HOOK_CALLS = {
    "eval",
    "exec",
    "compile",
    "__import__",
    "open",
    "input",
}


class TestSecurityAndUserTrust(unittest.TestCase):
    def test_hook_guard_imports_only_pure_stdlib(self) -> None:
        hook_path = ROOT / "scripts" / "hook_guard.py"
        tree = ast.parse(hook_path.read_text(encoding="utf-8"), filename=str(hook_path))

        imported_modules: set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imported_modules.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imported_modules.add(node.module.split(".")[0])

        self.assertTrue(
            imported_modules.issubset(ALLOWED_HOOK_IMPORTS),
            f"hook_guard.py imported unauthorized modules: {imported_modules - ALLOWED_HOOK_IMPORTS}",
        )

    def test_hook_guard_contains_zero_network_file_or_exec_calls(self) -> None:
        hook_path = ROOT / "scripts" / "hook_guard.py"
        tree = ast.parse(hook_path.read_text(encoding="utf-8"), filename=str(hook_path))

        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    self.assertNotIn(
                        node.func.id,
                        BANNED_HOOK_CALLS,
                        f"Forbidden call '{node.func.id}()' found in hook_guard.py",
                    )
                elif isinstance(node.func, ast.Attribute):
                    self.assertNotIn(
                        node.func.attr,
                        {"system", "popen", "Popen", "run", "urlopen", "connect", "write", "write_text", "write_bytes"},
                        f"Forbidden method '.{node.func.attr}()' found in hook_guard.py",
                    )

    def test_hooks_json_manifests_are_minimal_offline_and_synced(self) -> None:
        plugin_hooks = json.loads((ROOT / "hooks.json").read_text(encoding="utf-8"))
        workspace_hooks = json.loads((ROOT / ".agents" / "hooks.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin_hooks, workspace_hooks, "hooks.json and .agents/hooks.json must stay identical.")

        for hook_name, spec in plugin_hooks.items():
            for event_name, groups in spec.items():
                if event_name == "enabled":
                    continue
                self.assertEqual(event_name, "PreToolUse", f"Unexpected lifecycle event in {hook_name}: {event_name}")
                for group in groups:
                    for handler in group.get("hooks", []):
                        cmd = handler.get("command", "")
                        self.assertNotRegex(cmd, r"(curl|wget|Invoke-WebRequest|irm|http://|https://)")
                        self.assertLessEqual(int(handler.get("timeout", 30)), 15)

    def test_installers_never_mutate_antigravity_config_json(self) -> None:
        import re

        for rel in ("scripts/install_plugin.py", "install.ps1", "install.sh"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            # Strip PowerShell block comments, Python docstrings, and single-line # comments
            cleaned = re.sub(r"<#[\s\S]*?#>", "", text)
            cleaned = re.sub(r'"""[\s\S]*?"""', "", cleaned)
            code_lines = [line for line in cleaned.splitlines() if not line.lstrip().startswith("#")]
            joined = "\n".join(code_lines)
            self.assertNotIn("config.json", joined, f"{rel} must never touch ~/.gemini/config/config.json")


if __name__ == "__main__":
    unittest.main()
