"""Constitution, SemVer manifest, strict skill folder naming, and broken-link tests."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent


def load_verify_module():
    spec = importlib.util.spec_from_file_location("verify_repo", ROOT / "scripts" / "verify_repo.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestConstitutionAndManifest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.verify_mod = load_verify_module()

    def test_repository_passes_full_deterministic_verification(self) -> None:
        errors, stats = self.verify_mod.verify_repository(ROOT)
        self.assertEqual(errors, [], f"Repository verification errors: {errors}")
        self.assertGreaterEqual(stats["skills"], 17)
        self.assertGreater(stats["links"], 20)

    def test_every_skill_is_documented_in_readme_and_playbook(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        playbook = (ROOT / "PLAYBOOK.md").read_text(encoding="utf-8")
        for skill_dir in sorted((ROOT / "skills").iterdir()):
            if not skill_dir.is_dir():
                continue
            self.assertIn(
                f"./skills/{skill_dir.name}/SKILL.md",
                readme,
                f"Skill '{skill_dir.name}' is missing from README.md index.",
            )
            self.assertIn(
                skill_dir.name,
                playbook,
                f"Skill '{skill_dir.name}' is not referenced in PLAYBOOK.md.",
            )

    def test_verifier_catches_bom_bloat_mismatch_and_broken_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp)
            (fake / "rules").mkdir(parents=True)
            (fake / "templates").mkdir(parents=True)
            (fake / "assets").mkdir(parents=True)
            (fake / "skills" / "wrong-folder-name").mkdir(parents=True)

            # 1. Bloated >60 line rules/AGENTS.md with UTF-8 BOM
            bloated = "\n".join([f"- Rule line {i}" for i in range(65)])
            (fake / "rules" / "AGENTS.md").write_bytes(b"\xef\xbb\xbf" + bloated.encode("utf-8"))
            (fake / "templates" / "GLOBAL_GEMINI_MD_TEMPLATE.md").write_text("# OK\n", encoding="utf-8")
            (fake / "templates" / "AGENTS_MD_TEMPLATE.md").write_text("# OK\n", encoding="utf-8")

            # 2. Invalid SemVer in plugin.json
            (fake / "plugin.json").write_text('{"name":"x","version":"v1.2","suggestedPrompts":["hi"]}', encoding="utf-8")
            (fake / "hooks.json").write_text("{}", encoding="utf-8")

            # 3. Folder name != frontmatter name + broken link
            (fake / "skills" / "wrong-folder-name" / "SKILL.md").write_text(
                "---\nname: actual-skill-name\nversion: 1.0.0\ndescription: Test skill\n---\n\nSee [missing](./nope.md).\n",
                encoding="utf-8",
            )

            errors, _ = self.verify_mod.verify_repository(fake)
            joined = "\n".join(errors)
            self.assertIn("[BOM]", joined)
            self.assertIn("[BLOAT]", joined)
            self.assertIn("[SEMVER]", joined)
            self.assertIn("[SKILL_NAME_MISMATCH]", joined)
            self.assertIn("[BROKEN_LINK]", joined)


if __name__ == "__main__":
    unittest.main()
