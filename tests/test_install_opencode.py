import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import install_opencode


class InstallOpenCodeTests(unittest.TestCase):
    def test_preview_lists_agents_and_skills(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            operations = install_opencode.plan(target, write_agents_md=True)
            kinds = {kind for _, _, kind in operations}
            self.assertIn("agent", kinds)
            self.assertIn("skill", kinds)
            self.assertIn("agents-md", kinds)

    def test_apply_creates_assets_without_overwriting(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            operations = install_opencode.plan(target, write_agents_md=True)
            chief_source = ROOT / ".github" / "agents" / "chief-orchestrator.agent.md"
            rendered = install_opencode.transformed_agent(chief_source)
            self.assertIn("mode: primary", rendered)
            self.assertIn("# Chief Engineering Orchestrator", rendered)
            chief_dest = target / ".opencode" / "agents" / "uet-chief-orchestrator.md"
            chief_dest.parent.mkdir(parents=True, exist_ok=True)
            chief_dest.write_text("EXISTING", encoding="utf-8")
            conflicts = [dest for _, dest, _ in operations if dest.exists()]
            self.assertIn(chief_dest, conflicts)


if __name__ == "__main__":
    unittest.main()
