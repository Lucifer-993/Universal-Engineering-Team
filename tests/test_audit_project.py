import tempfile
import unittest
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from audit_project import audit


class AuditProjectTests(unittest.TestCase):
    def test_finds_broken_css_and_image_references(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_text(
                '<link rel="stylesheet" href="missing.css">'
                '<img src="missing.png">',
                encoding="utf-8",
            )
            findings = audit(root)
            categories = {item["category"] for item in findings}
            self.assertIn("broken-local-reference", categories)

    def test_finds_php_sql_interpolation_and_missing_where(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "app.php").write_text(
                '<?php $id=$_GET["id"]; $db->query("SELECT * FROM users WHERE id=".$id); ?>',
                encoding="utf-8",
            )
            (root / "delete.sql").write_text(
                "DELETE FROM users;",
                encoding="utf-8",
            )
            findings = audit(root)
            categories = {item["category"] for item in findings}
            self.assertIn("php-sql-risk", categories)
            self.assertIn("sql-destructive-operation", categories)


if __name__ == "__main__":
    unittest.main()
