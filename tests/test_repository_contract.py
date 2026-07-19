"""Deterministic release checks for repository entry points and safety boundaries."""
from __future__ import annotations

import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryContractTests(unittest.TestCase):
    def test_required_entry_points_exist(self) -> None:
        for relative in (
            "SKILL.md", "agents/openai.yaml", "references/software_capability_matrix.yaml",
            "project_control/project_state_template.yaml", "docs/USAGE.md", "docs/USAGE_EN.md",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_scripts_are_parseable_and_do_not_launch_commands(self) -> None:
        forbidden = {"system", "popen", "run", "call", "check_call", "check_output"}
        for script in (ROOT / "scripts").glob("*.py"):
            tree = ast.parse(script.read_text(encoding="utf-8"), filename=str(script))
            for node in ast.walk(tree):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                    self.assertFalse(
                        isinstance(node.func.value, ast.Name)
                        and node.func.value.id in {"os", "subprocess"}
                        and node.func.attr in forbidden,
                        f"command launcher in {script}",
                    )

    def test_skill_declares_manual_execution_boundary(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("does **not** execute", text)
        self.assertIn("planned parameters", text)
        self.assertIn("actual parameters", text)


if __name__ == "__main__":
    unittest.main()
