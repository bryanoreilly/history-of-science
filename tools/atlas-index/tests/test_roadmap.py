import json
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[3]

class RoadmapTests(unittest.TestCase):
    def test_registry_and_routes(self):
        data=json.loads((ROOT/"developer-roadmap/resources.json").read_text())
        names=[r["name"] for r in data["resources"]]
        self.assertEqual(len(names),len(set(names)))
        research={r["name"] for r in data["resources"] if r["kind"]=="research"}
        for row in data["resources"]:
            self.assertTrue(row["url"].startswith("https://"))
            self.assertTrue(row["category"] and row["purpose"])
        for route in data["routes"]:
            self.assertTrue(set(route["order"])<=research)
        readable=(ROOT/"developer-roadmap/resources.md").read_text()
        for row in data["resources"]:
            self.assertIn(row["url"],readable)
    def test_status_register(self):
        data=json.loads((ROOT/"developer-roadmap/roadmap.json").read_text())
        ids=[r["id"] for r in data["tasks"]]
        self.assertEqual(ids,[f"KE-{n:02}" for n in range(1,13)])
        markdown=(ROOT/"developer-roadmap/README.md").read_text()
        for item in data["tasks"]:
            self.assertIn(f"| {item['id']} | {item['title']} | {item['status']} |",markdown)
            self.assertIn(item["status"],{"implemented","partial","planned","blocked"})
