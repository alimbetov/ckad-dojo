"""Canonical permutation preflight checks; no claim of independent review."""
import unittest
from bank import load_bank
from localization import load_translations
from audit_answer_permutation import audit,audit_question

class CanonicalPermutationAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank()
        cls.translations=load_translations(cls.items)
    def test_full_canonical_preflight(self):
        r=audit(self.items,self.translations)
        self.assertEqual(r["questions"],1000)
        self.assertEqual(r["options"],4111)
        self.assertEqual(r["multi_select"],102)
        self.assertEqual(r["counts"],{"PREFLIGHT_CLEAR":1000})
        self.assertEqual({x["id"] for x in r["rows"] if x["findings"]},{"OCP25-J01-037","OCP25-J06-077"})
    def test_fail_closed_for_position_refs_and_stale_dispositions(self):
        q=next(x for x in self.items if x["id"]=="OCP25-J06-077")
        t=self.translations[q["id"]]
        self.assertTrue(all(f["disposition"] for f in audit_question(q,t)))
        q={**q,"options":{**q["options"],"D":"A and C"}}
        self.assertTrue(any(f["disposition"] is None for f in audit_question(q,t)))
        self.assertTrue(any(f["disposition"] is None for f in audit_question(q,None)))
        t={**t,"prompt_ru":"Выберите первый вариант."}
        self.assertTrue(any(f["disposition"] is None for f in audit_question(q,t)))
