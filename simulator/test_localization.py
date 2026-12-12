"""Study localization contract; translations are drafts, not independent review."""
import unittest
from bank import load_bank
from learning import revision
from localization import load_translations,translation_for,paired_parts
from knowledge import load_interactive_pairs
from audit_localization import audit
from app import question
from engine import Store
from pathlib import Path
import tempfile

class LocalizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank()
        cls.translations=load_translations(cls.items)
        cls.q=next(q for q in cls.items if q["id"]=="OCP25-J02-013")
    def test_inventory_and_source_binding(self):
        self.assertEqual(len(self.translations),1000)
        self.assertEqual({q["module"] for q in self.items if q["id"] in self.translations},{f"J{i:02}" for i in range(1,13)})
        for q in self.items:
            t=translation_for(q,self.translations)
            if t:
                self.assertEqual(t["source_prompt"],q["prompt"])
                self.assertEqual(t["source_options"],q["options"])
                self.assertEqual(set(t["options_ru"]),set(q["options"]))
                self.assertTrue(any("\u0400"<=c<="\u04ff" for c in t["prompt_ru"]))
                list(paired_parts(q["prompt"],t["prompt_ru"]))
        self.assertEqual(sum(i.startswith("OCP25-J03-") for i in self.translations),90)
        q=self.q;before=revision(q);t=translation_for(q,self.translations)
        self.assertIsNotNone(t);self.assertEqual(t["options_ru"]["A"],"Ошибка компиляции")
        self.assertEqual(revision(q),before)
        self.assertIsNone(translation_for({**q,"prompt":q["prompt"]+" revised"},self.translations))
        self.assertIsNone(translation_for({**q,"options":{**q["options"],"A":"Changed"}},self.translations))
    def test_shared_code_and_strict_mode(self):
        q=self.q
        with tempfile.TemporaryDirectory() as tmp:
            s=Store(Path(tmp)/"db",lambda:1000)
            try:
                aid=s.start(0,[q]);a=s.get(aid)
                html=question(a,0,"token",1000,self.translations)
                self.assertIn('id="learning-language"',html)
                self.assertIn("Ошибка компиляции",html)
                self.assertEqual(html.count('class="code-frame"'),1)
                self.assertNotIn("Explanation (English)</h3>",html)
                strict=question({**a,"form":1},0,"token",1000,self.translations)
                self.assertNotIn('id="learning-language"',strict)
                self.assertNotIn("Ошибка компиляции",strict)
                self.assertEqual(s.get(aid),a)
            finally:s.close()
    def test_complete_bank_and_pairs_render_audit(self):
        items=[*self.items,*(p["variant"] for p in load_interactive_pairs(self.items).values())]
        r=audit(items,load_translations(items))
        self.assertEqual(r["questions"],1749)
        self.assertEqual(r["canonical_questions"],1000)
        self.assertEqual(r["options"],7107)
        self.assertEqual(r["problems"],[])
        self.assertEqual(r["independent_reviewed"],0)
    def test_fallback(self):
        q=self.q
        with tempfile.TemporaryDirectory() as tmp:
            s=Store(Path(tmp)/"db",lambda:1000)
            try:
                html=question(s.get(s.start(0,[q])),0,"token",1000,{})
                self.assertIn("Русский перевод пока недоступен",html)
                self.assertIn('data-study-lang="en-fallback"',html)
            finally:s.close()
