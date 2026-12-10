"""Exercise the installed helper through its CLI using disposable Git projects."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "skills/ship-workflow/scripts/learn.py"

class Learning(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        for name in ("first", "second"):
            subprocess.run(["git", "init", "-q", str(self.root / name)], check=True)
        self.first = self.root / "first"

    def run_tool(self, *args, cwd=None, ok=True):
        p = subprocess.run([sys.executable, str(TOOL), *args], cwd=cwd or self.first,
                           text=True, capture_output=True)
        if not ok:
            self.assertNotEqual(p.returncode, 0)
            return
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_read_only_and_project_scope(self):
        self.assertEqual(self.run_tool("history", "fix", "standard")["groups"], [])
        self.assertFalse((self.first / ".ship-workflow-local").exists())
        self.run_tool("record", "fix", "standard", "--item", "a", "--host", "codex", "--outcome", "verified")
        self.assertEqual(self.run_tool("history", "fix", "standard", cwd=self.root / "second")["groups"], [])
        self.assertEqual(self.run_tool("history", "ui", "standard")["groups"], [])
        self.assertEqual(self.run_tool("history", "fix", "light")["groups"], [])
        self.run_tool("history", "fix", "standard", cwd=self.root, ok=False)
        self.assertEqual(subprocess.check_output(["git","status","--porcelain"],cwd=self.first), b"")

    def test_existing_unowned_directory_is_preserved(self):
        folder = self.first / ".ship-workflow-local"
        folder.mkdir()
        (folder / "notes").write_text("keep")
        self.run_tool("record", "fix", "standard", "--item", "a", "--host", "codex", "--outcome", "verified", ok=False)
        self.assertEqual(list(folder.iterdir()), [folder / "notes"])

    def test_retries_missing_values_and_availability(self):
        args = ["record","fix","standard","--item","a","--host","codex","--outcome","verified"]
        self.assertTrue(self.run_tool(*args)["recorded"])
        self.assertFalse(self.run_tool(*args)["recorded"])
        self.run_tool(*args, "--seconds", "22", ok=False)
        args[4] = "b"
        self.run_tool(*args, "--seconds","30","--rework","0")
        self.run_tool("record","fix","standard","--item","c","--host","claude","--outcome","unavailable")
        sub = self.first / "src"
        sub.mkdir()
        groups = self.run_tool("history","fix","standard",cwd=sub)["groups"]
        claude, codex = groups
        self.assertEqual(claude["outcomes"]["unavailable"], 1)
        self.assertEqual(claude["outcomes"]["failed"], 0)
        self.assertEqual(codex["outcomes"]["verified"], 2)
        self.assertEqual(codex["verified_metrics"]["seconds"], {"n":1, "median":30})
        self.assertEqual(codex["verified_metrics"]["tokens"], {"n":0, "median":None})
        self.assertEqual(codex["verified_metrics"]["rework"], {"n":1, "median":0})
        self.run_tool(*args, "--usd","nan",ok=False)
        self.run_tool(*args, "--seconds","-1",ok=False)

if __name__ == "__main__":
    unittest.main()
