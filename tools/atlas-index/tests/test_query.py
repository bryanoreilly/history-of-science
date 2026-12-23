import sys
from pathlib import Path
import sqlite3
import unittest
sys.path.insert(0,str(Path(__file__).parents[1]))
import query
import build
import test_build

class QueryTests(unittest.TestCase):
    def test_queries_and_conflicts(self):
        fixture=test_build.BuildTests(); fixture.setUp()
        try:
            p=fixture.root/"02-people/a.md"
            p.write_text(p.read_text().replace("status: developing","status: developing\naliases: [Test Alias]\nenrichment:\n  wikidata_id: Q123\nexternal_ids:\n  wikidata: Q124"))
            p2=fixture.root/"03-discoveries-and-theories/b.md"
            p2.write_text(p2.read_text().replace("status: developing","status: developing\nexternal_ids:\n  wikidata: Q123"))
            report=build.build(fixture.root,fixture.output,"fixture")
            self.assertFalse(report["errors"])
            self.assertEqual(report["counts"]["external_identifiers"],3)
            self.assertEqual(len(report["warnings"]),2)
            with sqlite3.connect(fixture.output/"history-of-science.sqlite") as db:
                db.row_factory=sqlite3.Row
                self.assertEqual(query.find(db,"Test Alias",4)[0]["id"],"PER-0001")
                self.assertEqual(len(query.find(db,"Q123",5)),2)
                self.assertEqual(query.find(db,"Q124",5)[0]["id"],"PER-0001")
                self.assertTrue(query.find(db,"concept",1))
                self.assertEqual(len(query.related(db,"PER-0001",10)["typed_edges"]),1)
                self.assertEqual(len(query.audit(db,10)["shared_identities"]),1)
                self.assertEqual(query.sources(db,"PER-0001",10),[])
        finally:fixture.tearDown()
    def test_route_registry(self):
        results=query.route("YouTube")
        self.assertTrue(any("YouTube" in r["name"] for r in results))
        self.assertTrue(all(s["url"].startswith("https://") for r in results for s in r["sources"]))
    def test_normalization(self):
        self.assertEqual(build.normalize_external("doi","https://doi.org/10.1234/ABC"),"10.1234/abc")
        self.assertEqual(build.normalize_external("youtube","KfODG5REyss"),"KfODG5REyss")
        self.assertIsNone(build.normalize_external("wikidata","not a qid"))
