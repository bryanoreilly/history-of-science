import importlib.util
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

spec=importlib.util.spec_from_file_location("atlas_build",Path(__file__).parents[1]/"build.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)

class BuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.output=self.root/"build/atlas"
        (self.root/"_schemas").mkdir()
        (self.root/"_schemas/connection-vocabulary.md").write_text("- developed\n")
        for p in ("02-people","03-discoveries-and-theories","07-connections"):
            (self.root/p).mkdir()
        self.put("02-people/a.md","PER-0001","person","Example Person","[concept](../03-discoveries-and-theories/b.md)")
        self.put("03-discoveries-and-theories/b.md","CON-0001","discovery","Example Concept","A concept.")
        edge="PER-0001 | developed | CON-0001 | Example evidence | https://example.org"
        self.put("07-connections/c.md","CT-0001","connection-tree","Example Tree",edge+"\n"+edge)
    def tearDown(self): self.tmp.cleanup()
    def put(self,path,id,typ,name,body):
        (self.root/path).write_text(f"---\nid: {id}\ntype: {typ}\nname: {name}\nstatus: developing\n---\n{body}\n")
    def test_build(self):
        report=mod.build(self.root,self.output,"fixture")
        self.assertEqual(report["errors"],[])
        self.assertEqual(report["counts"]["entities"],3)
        self.assertEqual(report["counts"]["relationships"],1)
        self.assertEqual(report["counts"]["relationship_origins"],2)
        self.assertEqual(report["counts"]["cross_references"],1)
        db=sqlite3.connect(self.output/"history-of-science.sqlite")
        self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0],"ok")
        self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(),[])
        self.assertEqual(db.execute("SELECT source_name,target_name FROM relationship_details").fetchall(),[("Example Person","Example Concept")])
        self.assertEqual(db.execute("SELECT id FROM entity_search WHERE entity_search MATCH 'concept' ORDER BY id").fetchall(),[("CON-0001",),("PER-0001",)])
        db.close()
        first=(self.output/"atlas-index.json").read_bytes()
        mod.build(self.root,self.output,"fixture")
        self.assertEqual(first,(self.output/"atlas-index.json").read_bytes())
    def test_duplicate_id_preserves_last_good(self):
        mod.build(self.root,self.output,"fixture")
        old=(self.output/"history-of-science.sqlite").read_bytes()
        self.put("02-people/new.md","PER-0001","person","Duplicate","Invalid.")
        report=mod.build(self.root,self.output,"fixture")
        self.assertTrue(report["errors"])
        self.assertEqual(old,(self.output/"history-of-science.sqlite").read_bytes())
        self.assertTrue((self.output/"validation-failed.json").exists())
    def test_dangling_relationship(self):
        self.put("07-connections/c.md","CT-0001","connection-tree","Example Tree","PER-0001 | developed | CON-9999 | Example | source")
        report=mod.build(self.root,self.output,"fixture")
        self.assertTrue(report["errors"])
        self.assertFalse((self.output/"history-of-science.sqlite").exists())

if __name__=="__main__":unittest.main()
