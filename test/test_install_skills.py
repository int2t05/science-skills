"""通过真实 CLI 和临时文件系统验证 science-skills 发行包与钩子。"""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / "scripts" / "install-skills.py"


class InstallationTests(unittest.TestCase):
    """验证清单一致性、自包含安装、冲突保护与本地修改保留。"""

    def test_native_plugin_catalog_covers_all_skills(self):
        """Claude 与 Codex 插件清单必须版本一致并覆盖全部技能。"""
        codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(codex["version"], claude["version"])
        self.assertEqual(codex["hooks"], {"hooks": {}})
        discovered = set()
        for value in codex["skills"]:
            self.assertTrue(value.startswith("./"))
            directory = (ROOT / value).resolve()
            self.assertTrue(directory.is_relative_to(ROOT))
            discovered.update(p.parent.relative_to(ROOT).as_posix() for p in directory.glob("*/SKILL.md"))
        self.assertEqual(discovered, {p.removeprefix("./") for p in claude["skills"]})
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(catalog["name"], "int2t05-science")
        self.assertEqual(catalog["plugins"][0]["name"], codex["name"])
        self.assertEqual((ROOT / catalog["plugins"][0]["source"]["path"]).resolve(), ROOT)

    def run_install(self, destination, *arguments):
        return subprocess.run(
            [sys.executable, str(INSTALLER), "--dest", str(destination), *arguments],
            capture_output=True,
            text=True,
        )

    def test_all_skills_are_self_contained_and_idempotent(self):
        """全量安装后所有相对链接均可在安装目录内解析，重复安装幂等。"""
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            result = self.run_install(destination)
            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
            expected = {Path(item).name for item in manifest["skills"]}
            self.assertEqual({p.parent.name for p in destination.glob("*/SKILL.md")}, expected)
            self.assertEqual(len(list(destination.rglob("SKILL.md"))), len(expected))
            self.assertTrue((destination / "peer-review/_pack/references/research-principles.md").is_file())
            for adapter in destination.glob("*/agents/openai.yaml"):
                line = next(
                    value for value in adapter.read_text(encoding="utf-8").splitlines()
                    if value.strip().startswith("short_description:")
                )
                description = json.loads(line.split(":", 1)[1].strip())
                self.assertGreaterEqual(len(description), 25, str(adapter))
                self.assertLessEqual(len(description), 64, str(adapter))
            for path in destination.rglob("*.md"):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("${CLAUDE_PLUGIN_ROOT}", text, str(path))
                prose = re.sub(r"^\s*```[^\n]*\n.*?^\s*```\s*$", "", text, flags=re.M | re.S)
                prose = re.sub(r"`[^`\n]*`", "", prose)
                for value in re.findall(r"\]\(([^\s()]+)\)", prose):
                    if value.startswith("#") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", value):
                        continue
                    target = (path.parent / value.split("#")[0]).resolve()
                    self.assertTrue(target.is_relative_to(destination), f"{path}: {value}")
                    self.assertTrue(target.exists(), f"{path}: {value}")
            snapshot = {str(p): p.read_bytes() for p in destination.rglob("*") if p.is_file()}
            second = self.run_install(destination)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertIn("0 of", second.stdout)
            self.assertEqual(snapshot, {str(p): p.read_bytes() for p in destination.rglob("*") if p.is_file()})

    def test_conflict_prevents_partial_install(self):
        """存在非本包管理的同名目录时拒绝部分安装。"""
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary)
            conflict = destination / "peer-review"
            conflict.mkdir()
            conflict.joinpath("SKILL.md").write_text("User-owned skill", encoding="utf-8")
            result = self.run_install(destination, "--skill", "literature-search", "--skill", "peer-review")
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((destination / "literature-search").exists())
            self.assertEqual(conflict.joinpath("SKILL.md").read_text(encoding="utf-8"), "User-owned skill")

    def test_local_edits_are_preserved_even_with_replace(self):
        """已安装技能被人工修改后，即使带 --replace 也不会被覆盖。"""
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary)
            first = self.run_install(destination, "--skill", "literature-search")
            self.assertEqual(first.returncode, 0, first.stderr)
            path = destination / "literature-search" / "SKILL.md"
            path.write_text("Local edit", encoding="utf-8")
            update = self.run_install(destination, "--skill", "literature-search", "--replace")
            self.assertNotEqual(update.returncode, 0)
            self.assertEqual(path.read_text(encoding="utf-8"), "Local edit")

    def test_unknown_skill_and_source_destination_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "not-created"
            invalid = self.run_install(destination, "--skill", "not-a-skill")
            self.assertNotEqual(invalid.returncode, 0)
            self.assertFalse(destination.exists())
        source = self.run_install(ROOT / ".agents" / "skills", "--skill", "peer-review")
        self.assertNotEqual(source.returncode, 0)

    def test_claude_hook_emits_current_rules_as_valid_json(self):
        """SessionStart 钩子必须输出合法 JSON 且包含当前技能数量与原则。"""
        bash = shutil.which("bash")
        if not bash:
            self.skipTest("Bash is required by the Claude SessionStart hook")
        environment = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(ROOT))
        environment.pop("CURSOR_PLUGIN_ROOT", None)
        environment.pop("COPILOT_CLI", None)
        result = subprocess.run(
            [bash, "hooks/session-start"],
            cwd=ROOT,
            env=environment,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("23 skills", context)
        self.assertIn("Evidence first", context)
        self.assertNotIn(b"\r\n", (ROOT / "hooks/run-hook.cmd").read_bytes())


if __name__ == "__main__":
    unittest.main()
