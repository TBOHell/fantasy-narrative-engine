import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest


class LaunchTests(unittest.TestCase):
    def test_cross_process(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def run(*args):
                launcher = Path(__file__).resolve().parents[1] / "play.py"
                return subprocess.check_output([sys.executable,str(launcher),"--db","w.db","--once",*args],
                                               cwd=root,text=True)
            run("--save","--export","first.json")
            pid = run("--list").split()[0]
            run("--open",pid,"--reroll","practice","--save","--export","second.json")
            old,new = [json.loads((root / file).read_text())["snapshot"] for file in ("first.json","second.json")]
            self.assertNotEqual(old["revision"],new["revision"])
            def roles(doc):
                return {tuple(sorted(r.items())) for r in doc["fact_role"]}
            for source,other in [(old,new),(new,old)]:
                changed = roles(source)-roles(other)
                self.assertEqual({dict(row)["fact_id"] for row in changed},
                                 {"gen.practice.0","local.response.practice","local.use"})
                self.assertEqual(len(changed),3)
            conn = sqlite3.connect(root/"w.db")
            try:
                self.assertEqual(conn.execute("SELECT parent_revision_id FROM revision WHERE revision_id=?",
                                              (new["revision"],)).fetchone(), (old["revision"],))
                self.assertEqual(conn.execute("PRAGMA foreign_key_check").fetchall(),[])
            finally:
                conn.close()
