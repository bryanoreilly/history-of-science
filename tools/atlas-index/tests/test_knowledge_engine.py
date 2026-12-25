import json
from pathlib import Path
import sqlite3
import unittest
import test_build
mod=test_build.mod

class KnowledgeEngineTests(unittest.TestCase):
    def setUp(self):
        self.fixture=test_build.BuildTests()
        self.fixture.setUp()
        self.root=self.fixture.root
        self.output=self.fixture.output
        self.tree=self.root/"07-connections/c.md"
        vocab=self.root/"_schemas/connection-vocabulary.md"
        vocab.write_text(vocab.read_text()+"- requires-knowledge-of\n- occurred-at\n")
    def tearDown(self): self.fixture.tearDown()
    def build(self): return mod.build(self.root,self.output,"fixture")
    def tree_lines(self,lines): self.fixture.put("07-connections/c.md","CT-0001","connection-tree","Example",lines)
    def payload(self): return json.loads((self.output/"atlas-index.json").read_text())
    def test_permanent_id_survives_citation_revision(self):
        self.tree_lines("REL-0001 | PER-0001 | developed | CON-0001 | evidence | https://example.org")
        self.assertFalse(self.build()["errors"])
        self.assertEqual(self.payload()["relationship_details"][0]["edge_key"],"REL-0001")
        self.tree.write_text(self.tree.read_text().replace("https://example.org","https://example.org/new"))
        self.assertFalse(self.build()["errors"])
        self.assertEqual(self.payload()["relationship_details"][0]["edge_key"],"REL-0001")
    def test_conflicting_id_and_legacy_duplicate(self):
        self.tree_lines("REL-0001 | PER-0001 | developed | CON-0001 | evidence | source\nREL-0001 | CON-0001 | developed | PER-0001 | evidence | source")
        self.assertTrue(any("Conflicting permanent" in x["message"] for x in self.build()["errors"]))
        self.tree_lines("REL-0001 | PER-0001 | developed | CON-0001 | evidence | source\nPER-0001 | developed | CON-0001 | evidence | source")
        self.assertTrue(any("Legacy and permanent" in x["message"] for x in self.build()["errors"]))
    def test_prerequisite_cycle(self):
        self.tree_lines("PER-0001 | requires-knowledge-of | CON-0001 | evidence | source\nCON-0001 | requires-knowledge-of | PER-0001 | evidence | source")
        self.assertTrue(any("Prerequisite cycle" in x["message"] for x in self.build()["errors"]))
    def test_event_and_narrative_prototype(self):
        self.fixture.put("07-connections/narrative.md","NAR-0001","narrative","Example story","A candidate.")
        p=self.root/"07-connections/narrative.md"
        p.write_text(p.read_text().replace("status: developing","status: stub\nnarrative_stage: prototype\nanchor_ids: [PER-0001]"))
        self.assertFalse(self.build()["errors"])
        self.assertEqual(len(self.payload()["narrative_candidates"][0]["candidate_edges"]),1)
        self.assertEqual(self.payload()["narrative_candidates"][0]["stage"],"prototype")
        self.fixture.put("07-connections/event.md","EVT-0001","historical-event","Example event","An event.")
        self.assertTrue(any("Event requires" in x["message"] for x in self.build()["errors"]))
    def test_valid_event(self):
        p=self.root/"09-research-and-sources";p.mkdir()
        self.fixture.put("09-research-and-sources/source.md","SRC-0001","source","Example source","Source.")
        self.fixture.put("07-connections/event.md","EVT-0001","historical-event","Example event","An event.")
        p=self.root/"07-connections/event.md"
        p.write_text(p.read_text().replace("status: developing","status: developing\ndate: '1894'\ndate_precision: year\ndate_certainty: established\nevent_kind: observation\nparticipants: [PER-0001]\nrelated_ids: [CON-0001]\nsource_ids: [SRC-0001]\nplaces: []\nplace_gap: verified site unavailable"))
        self.assertFalse(self.build()["errors"])
        self.assertEqual(self.payload()["manifest"]["types"]["historical-event"],1)
    def test_health_is_bounded_coverage(self):
        self.assertFalse(self.build()["errors"])
        health={r["id"]:r for r in self.payload()["knowledge_health"]["metrics"]}
        self.assertEqual(health["stable-rel"]["numerator"],0)
        self.assertEqual(health["stable-rel"]["denominator"],1)
        self.assertEqual(health["dk-biographies"]["denominator"],0)
        self.assertTrue(self.payload()["knowledge_health"]["unmeasured"])
    def test_dangling_narrative_anchor(self):
        self.fixture.put("07-connections/narrative.md","NAR-0001","narrative","Example story","A candidate.")
        p=self.root/"07-connections/narrative.md"
        p.write_text(p.read_text().replace("status: developing","status: stub\nnarrative_stage: prototype\nanchor_ids: [PER-9999]"))
        self.assertTrue(any("Invalid anchor_ids" in x["message"] for x in self.build()["errors"]))
