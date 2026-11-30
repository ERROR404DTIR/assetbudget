import tempfile, unittest
from pathlib import Path
from main import scan, enforce
class AssetBudgetTests(unittest.TestCase):
    def test_scans_only_known_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/"app.js").write_text("123"); (root/"notes.md").write_text("x")
            report=scan(root); self.assertEqual(report["count"],1); self.assertEqual(report["total_bytes"],3)
    def test_enforces_total_and_file_limits(self):
        report={"total_bytes":12,"files":[{"path":"a.js","bytes":12}]}
        self.assertEqual(len(enforce(report,10,8)),2)
if __name__=="__main__": unittest.main()
