import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"tracks/spring-professional"

class SpringKnowledgeTests(unittest.TestCase):
    def test_source_inventory(self):
        m=json.loads((ROOT/"sources/obsidian-manifest.json").read_text(encoding="utf-8"))
        seen=set()
        for b in m["batches"]:
            d=json.loads((ROOT/"knowledge"/(b["batch"]+".json")).read_text(encoding="utf-8"))
            self.assertEqual(d["status"],"SOURCE_NORMALIZED_NOT_EXAM")
            self.assertEqual(d["source"],dict(repository=m["repository"],commit=m["commit"],path=b["path"],blob=b["blob"]))
            self.assertEqual([c["id"] for c in d["cards"]],b["card_ids"])
            for c in d["cards"]:
                self.assertNotIn(c["id"],seen)
                seen.add(c["id"])
                for k in ("question_en","question_ru","answer_source","explanation_source","exam_trap_source"):
                    self.assertTrue(c[k].strip(),(c["id"],k))
        self.assertEqual(len(seen),m["total"])
