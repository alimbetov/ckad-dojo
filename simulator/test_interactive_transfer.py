"""Published exact variant pilot, never independent readiness."""
import tempfile
import unittest
from pathlib import Path
from bank import load_bank
from knowledge import load_interactive_pairs,load_pairs,configuration,TRANSFER_FORM,pair_report
from engine import Store,score
from app import question
from localization import load_translations

class InteractiveTransferTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank()
        cls.pairs=load_interactive_pairs(cls.items)
    def test_inventory_and_no_answer_leak(self):
        self.assertEqual(len(load_pairs(self.items)),9)
        self.assertEqual(len(self.pairs),79)
        pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE"]
        self.assertEqual(len(pilot),70)
        self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-J10-%03d"%n for n in range(1,71)})
        self.assertEqual(sum(p["variant"]["options"][p["variant"]["correct"][0]] in ("NullPointerException","IllegalArgumentException","NoSuchFileException","FileAlreadyExistsException","NotSerializableException") for p in pilot),7)
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                p=pilot[0];q=p["variant"]
                aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                html=question(store.get(aid),0,"token",1000,load_translations([q]))
                self.assertIn("Каков точный вывод",html)
                self.assertNotIn(q["en"],html)
                self.assertNotIn(q["ru"],html)
                store.save(aid,0,q["correct"],confidence="SURE")
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                self.assertIsNone(score(store.get(aid))["threshold"])
            finally:store.close()
    def test_stale_source_rejected(self):
        changed=[{**q,"prompt":q["prompt"]+" changed"} if q["id"]=="OCP25-J10-001" else q for q in self.items]
        with self.assertRaisesRegex(ValueError,"Stale interactive"):
            load_interactive_pairs(changed)
