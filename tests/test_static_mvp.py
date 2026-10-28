import json
import tempfile
import unittest
from pathlib import Path

from src.reposentinel import audit, markdown_report


class StaticMvpTests(unittest.TestCase):
    def test_inventory_and_finding(self):
        root = Path(__file__).parent / "safe-fixtures"
        result = audit(root)
        self.assertEqual(result["mode"], "static_only")
        self.assertEqual(result["file_count"], 3)
        self.assertTrue(any(item["rule_id"] == "RS002" for item in result["findings"]))
        self.assertTrue(any(item["rule_id"] == "RS007" for item in result["findings"]))

    def test_report_is_json_serializable_and_markdown(self):
        result = audit(Path(__file__).parent / "safe-fixtures")
        json.dumps(result)
        self.assertIn("RepoSentinel static audit", markdown_report(result))

    def test_missing_root_fails_closed(self):
        with self.assertRaises(ValueError):
            audit(Path(tempfile.gettempdir()) / "reposentinel-does-not-exist")


if __name__ == "__main__":
    unittest.main()

