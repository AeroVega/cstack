"""Behavior checks for installing cstack into disposable projects."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "cstack.py"


class InstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="cstack-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_cli(self, *args: str | Path, expected: int = 0) -> subprocess.CompletedProcess[str]:
        result = subprocess.run(
            [sys.executable, str(CLI), *(str(arg) for arg in args)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            result.returncode,
            expected,
            f"command {args!r} returned {result.returncode}\nstdout: {result.stdout}\nstderr: {result.stderr}",
        )
        return result

    def test_codex_install_update_and_remove_preserves_local_instructions(self) -> None:
        project = self.root / "codex-project"
        project.mkdir()
        original = b"# Project rules\r\n\r\nKeep local instructions.\r\n"
        (project / "AGENTS.md").write_bytes(original)

        self.run_cli("install", project, "--agent", "codex", "--skills", "engineering-design,planning-and-execution")

        installed_agents = (project / "AGENTS.md").read_bytes()
        self.assertTrue(installed_agents.startswith(original))
        installed_skill = project / ".agents" / "skills" / "engineering-design" / "SKILL.md"
        self.assertEqual(installed_skill.read_bytes(), (ROOT / "plugins" / "cstack" / "skills" / "engineering-design" / "SKILL.md").read_bytes())

        self.run_cli("update", project, "--skills", "engineering-design")
        self.assertFalse((project / ".agents" / "skills" / "planning-and-execution" / "SKILL.md").exists())

        self.run_cli("remove", project)
        self.assertEqual((project / "AGENTS.md").read_bytes(), original)
        self.assertFalse((project / ".cstack" / "manifest.json").exists())

    def test_claude_install_and_remove_preserves_both_instruction_files(self) -> None:
        project = self.root / "claude-project"
        project.mkdir()
        original_agents = b"# Project rules\r\n\r\nKeep local instructions.\r\n"
        original_claude = b"# Claude notes\r\nKeep these too.\r\n"
        (project / "AGENTS.md").write_bytes(original_agents)
        (project / "CLAUDE.md").write_bytes(original_claude)

        self.run_cli("install", project, "--agent", "claude", "--skills", "full-stop")

        self.assertTrue((project / "AGENTS.md").read_bytes().startswith(original_agents))
        self.assertTrue((project / "CLAUDE.md").read_bytes().startswith(original_claude))
        self.assertTrue((project / ".claude" / "skills" / "full-stop" / "SKILL.md").is_file())
        self.run_cli("remove", project)
        self.assertEqual((project / "AGENTS.md").read_bytes(), original_agents)
        self.assertEqual((project / "CLAUDE.md").read_bytes(), original_claude)

    def test_agent_switch_removes_old_target_and_created_claude_file(self) -> None:
        project = self.root / "switch-project"
        project.mkdir()
        self.run_cli("install", project, "--agent", "claude", "--skills", "engineering-design")

        self.run_cli("update", project, "--agent", "codex")

        self.assertFalse((project / "CLAUDE.md").exists())
        self.assertFalse((project / ".claude" / "skills" / "engineering-design" / "SKILL.md").exists())
        self.assertTrue((project / ".agents" / "skills" / "engineering-design" / "SKILL.md").is_file())
        self.run_cli("remove", project)
        self.assertFalse((project / "AGENTS.md").exists())

    def test_guidance_can_be_added_to_a_skills_only_install_then_removed(self) -> None:
        project = self.root / "guidance-selection-project"
        project.mkdir()
        self.run_cli("install", project, "--guidance", "none", "--skills", "engineering-design")
        self.assertFalse((project / "AGENTS.md").exists())

        self.run_cli("update", project, "--guidance", "agents")
        self.assertTrue((project / "AGENTS.md").is_file())
        self.run_cli("remove", project)
        self.assertFalse((project / "AGENTS.md").exists())

    def test_remove_refuses_to_delete_an_edited_managed_skill(self) -> None:
        project = self.root / "edited-project"
        project.mkdir()
        self.run_cli("install", project, "--skills", "engineering-design")
        managed = project / ".agents" / "skills" / "engineering-design" / "SKILL.md"
        managed.write_text("local edit\n", encoding="utf-8")

        result = self.run_cli("remove", project, expected=1)

        self.assertIn("edited", result.stderr)
        self.assertEqual(managed.read_text(encoding="utf-8"), "local edit\n")
        self.assertTrue((project / ".cstack" / "manifest.json").is_file())

    def test_check_confirms_full_skill_catalog_in_each_agent_directory(self) -> None:
        sources = sorted(
            path for path in (ROOT / "plugins" / "cstack" / "skills").iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        )
        skill_names = [path.name for path in sources]
        for agent, skill_dir in (("codex", ".agents/skills"), ("claude", ".claude/skills")):
            with self.subTest(agent=agent):
                project = self.root / f"{agent}-check-project"
                project.mkdir()
                self.run_cli("install", project, "--agent", agent, "--skills", *skill_names)

                result = self.run_cli("check", project)

                self.assertIn(f"({agent}; skills: {', '.join(skill_names)})", result.stdout)
                for source in sources:
                    source_files = {
                        path.relative_to(source).as_posix(): path.read_bytes()
                        for path in source.rglob("*") if path.is_file()
                    }
                    installed = project / skill_dir / source.name
                    installed_files = {
                        path.relative_to(installed).as_posix(): path.read_bytes()
                        for path in installed.rglob("*") if path.is_file()
                    }
                    self.assertEqual(installed_files, source_files, f"{agent}: {source.name}")

    def test_skill_catalog_has_shared_discovery_metadata(self) -> None:
        sources = sorted(
            path for path in (ROOT / "plugins" / "cstack" / "skills").iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        )
        for source in sources:
            with self.subTest(skill=source.name):
                text = (source / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"), "missing YAML frontmatter")
                parts = text.split("---", 2)
                self.assertEqual(len(parts), 3, "frontmatter must have opening and closing delimiters")
                fields = {}
                for line in parts[1].splitlines():
                    if ":" in line:
                        key, value = line.split(":", 1)
                        fields[key.strip()] = value.strip().strip("\"'")
                self.assertEqual(fields.get("name"), source.name)
                self.assertTrue(fields.get("description"), "missing skill description")

    def test_check_detects_an_edited_managed_skill(self) -> None:
        project = self.root / "edited-check-project"
        project.mkdir()
        self.run_cli("install", project, "--skills", "engineering-design")
        managed = project / ".agents" / "skills" / "engineering-design" / "SKILL.md"
        managed.write_text("local edit\n", encoding="utf-8")

        result = self.run_cli("check", project, expected=1)

        self.assertIn("differs from the manifest", result.stderr)

    def test_check_detects_edited_managed_guidance(self) -> None:
        project = self.root / "edited-guidance-check-project"
        project.mkdir()
        self.run_cli("install", project, "--skills", "engineering-design")
        agents = project / "AGENTS.md"
        current = agents.read_text(encoding="utf-8")
        agents.write_text(
            current.replace(
                "<!-- cstack-managed:agents:end -->",
                "local edit\n<!-- cstack-managed:agents:end -->",
            ),
            encoding="utf-8",
        )

        result = self.run_cli("check", project, expected=1)

        self.assertIn("managed guidance is missing or differs", result.stderr)

    def test_install_collision_leaves_project_guidance_untouched(self) -> None:
        project = self.root / "collision-project"
        custom = project / ".agents" / "skills" / "engineering-design" / "SKILL.md"
        custom.parent.mkdir(parents=True)
        custom.write_text("owned by project\n", encoding="utf-8")

        result = self.run_cli("install", project, "--skills", "engineering-design", expected=1)

        self.assertIn("already exists", result.stderr)
        self.assertFalse((project / "AGENTS.md").exists())
        self.assertEqual(custom.read_text(encoding="utf-8"), "owned by project\n")


if __name__ == "__main__":
    unittest.main()
