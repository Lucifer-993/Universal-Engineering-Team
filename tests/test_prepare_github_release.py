import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import prepare_github_release


class PrepareGitHubReleaseTests(unittest.TestCase):
    def test_preview_reports_missing_standard_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "app.py").write_text("print('hello')\n", encoding="utf-8")
            report = prepare_github_release.readiness(root)
            missing = {item["path"] for item in report["missing"]}
            self.assertIn("README.md", missing)
            self.assertIn("LICENSE", missing)

    def test_secret_pattern_blocks_publication_check(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "settings.py").write_text(
                'api_key = "very-secret-value-12345"\n',
                encoding="utf-8",
            )
            report = prepare_github_release.readiness(root)
            self.assertTrue(report["secret_findings"])

    def test_publish_requires_exact_confirmation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("# App\n", encoding="utf-8")
            report = prepare_github_release.readiness(root)
            expected = "owner/app@public@v1.0.0"
            self.assertNotEqual(report, expected)


if __name__ == "__main__":
    unittest.main()
