"""Isolated filesystem integration tests for the one-step Antigravity plugin installer."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent


def load_installer_module():
    spec = importlib.util.spec_from_file_location("install_plugin", ROOT / "scripts" / "install_plugin.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestOneStepPluginInstaller(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.installer = load_installer_module()

    def test_dry_run_makes_zero_filesystem_changes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            gemini_home = Path(tmp) / ".gemini"
            res = self.installer.install_plugin(
                ROOT,
                gemini_home,
                with_global_constitution=True,
                dry_run=True,
                skip_agy=True,
            )
            self.assertTrue(res["dry_run"])
            self.assertFalse(gemini_home.exists(), "Dry-run must not create directories or files.")

    def test_fresh_install_idempotent_upgrade_backup_and_clean_uninstall(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            gemini_home = Path(tmp) / ".gemini"
            config_dir = gemini_home / "config"
            sibling_plugin = config_dir / "plugins" / "existing-user-plugin"
            sibling_plugin.mkdir(parents=True)
            (sibling_plugin / "plugin.json").write_text('{"name":"existing-user-plugin"}', encoding="utf-8")

            # Simulate sensitive Antigravity user config.json & custom non-empty GEMINI.md
            config_json = config_dir / "config.json"
            original_config = '{"userSettings":{"theme":"dark"},"plugins":{"existing-user-plugin":{"enabled":true}}}'
            config_json.write_text(original_config, encoding="utf-8")

            user_gemini_md = gemini_home / "GEMINI.md"
            custom_rule = "# My Existing Personal Rules\n- Keep custom domain glossary.\n"
            user_gemini_md.write_text(custom_rule, encoding="utf-8")

            # 1. Fresh install WITHOUT --with-global-constitution leaves GEMINI.md untouched
            res1 = self.installer.install_plugin(ROOT, gemini_home, with_global_constitution=False, skip_agy=True)
            installed_dir = Path(res1["plugin_dir"])
            self.assertTrue((installed_dir / "plugin.json").is_file())
            self.assertTrue((installed_dir / "rules" / "AGENTS.md").is_file())
            self.assertTrue((installed_dir / "hooks.json").is_file())
            self.assertEqual(res1["skills_count"], 17)
            self.assertEqual(user_gemini_md.read_text(encoding="utf-8"), custom_rule)
            self.assertEqual(config_json.read_text(encoding="utf-8"), original_config)

            # 2. Re-install WITH --with-global-constitution backs up custom GEMINI.md and leaves zero temp dirs
            res2 = self.installer.install_plugin(ROOT, gemini_home, with_global_constitution=True, skip_agy=True)
            self.assertTrue(res2["global_constitution_updated"])
            self.assertIsNotNone(res2["backup_path"])
            backup_file = Path(res2["backup_path"])
            self.assertTrue(backup_file.is_file())
            self.assertEqual(backup_file.read_text(encoding="utf-8"), custom_rule)
            self.assertLessEqual(len(user_gemini_md.read_text(encoding="utf-8").splitlines()), 60)

            leftover_staging = [
                p.name for p in (config_dir / "plugins").iterdir() if p.name.startswith(".gemini-best-practice-skills")
            ]
            self.assertEqual(leftover_staging, [], "Atomic swap must leave zero temporary staging folders.")

            # 3. In-place sync fallback (Windows live watcher lock simulation) prunes stale files cleanly
            import shutil

            stale_file = installed_dir / "skills" / "obsolete-stale-file.txt"
            stale_file.write_text("stale", encoding="utf-8")
            staging_sim = config_dir / "plugins" / ".staging-sim"
            self.installer.copy_bundle_items(ROOT, staging_sim)
            self.installer.sync_directory_in_place(staging_sim, installed_dir)
            shutil.rmtree(staging_sim)
            self.assertFalse(stale_file.exists(), "In-place sync must prune obsolete files.")

            # 4. Clean uninstall removes only this plugin and preserves config.json + sibling plugins
            un_res = self.installer.uninstall_plugin(gemini_home, dry_run=False)
            self.assertTrue(un_res["removed"])
            self.assertFalse(installed_dir.exists())
            self.assertTrue((sibling_plugin / "plugin.json").is_file())
            self.assertEqual(config_json.read_text(encoding="utf-8"), original_config)


if __name__ == "__main__":
    unittest.main()
