"""Answer permutation integrity, including persisted old and new attempts."""
import copy
import itertools
from html import escape
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from answer_permutation import snapshot,display_choices,canonical_choices,display_options,permutation,FIELD
from engine import Store,score
from learning import revision
from bank import load_bank
from knowledge import load_interactive_pairs,configuration,pair_report,TRANSFER_FORM
from localization import load_translations
from app import question,results

class FixedShuffle:
    def __init__(self,order):self.order=list(order)
    def shuffle(self,keys):keys[:]=self.order

class AnswerPermutationTests(unittest.TestCase):
    def test_every_permutation_and_multi_select(self):
        q={"prompt":"P","options":dict(A="one",B="two",C="three",D="four"),"correct":["A","C"]}
        original=copy.deepcopy(q)
        for order in itertools.permutations("ABCD"):
            p=snapshot(q,FixedShuffle(order))
            self.assertEqual(revision(p),revision(q))
            self.assertEqual(canonical_choices(p,display_choices(p,q["correct"])),q["correct"] if order.index("A")<order.index("C") else ["C","A"])
            self.assertEqual({v for _,_,v in display_options(p)},set(q["options"].values()))
        self.assertEqual(q,original)
        self.assertEqual(display_choices(q,["A"]),["A"])
        with self.assertRaises(ValueError):canonical_choices(q,["A","A"])
        with self.assertRaises(ValueError):canonical_choices(q,["Z"])
        with self.assertRaises(ValueError):permutation({**q,FIELD:{"A":"A"}})

    def test_transfer_snapshot_bilingual_restart_and_history(self):
        items,_=load_bank()
        pairs=load_interactive_pairs(items)
        p=pairs["TRANSFER-EXACT-J05-001"];q=p["variant"]
        translations=load_translations([q])
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"study.db"
            store=Store(path,lambda:1000)
            try:
                sid=store.start(0,[p["source"]])
                store.save(sid,0,p["source"]["correct"],confidence="SURE")
                store.finish(sid)
                store.clock=lambda:1001
                with patch("answer_permutation.SystemRandom",return_value=FixedShuffle("DCBA")):
                    aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                a=store.get(aid);snap=a["questions"][0]
                self.assertEqual(permutation(snap),dict(A="D",B="C",C="B",D="A"))
                self.assertEqual(revision(snap),revision(q))
                self.assertEqual(store.start_generated(TRANSFER_FORM,[q],configuration(p)),aid)
                html=question(a,0,"token",1001,translations)
                self.assertNotIn(FIELD,html)
                self.assertNotIn("Attempt letters",html)
                self.assertNotIn(q["en"],html)
                self.assertNotIn(q["ru"],html)
                for label,k,v in display_options(snap):
                    self.assertIn('name="choice" value="'+label+'"',html)
                    self.assertIn(escape(translations[q["id"]]["options_ru"][k]),html)
                shown=display_choices(snap,q["correct"])
                store.save(aid,0,canonical_choices(snap,shown),confidence="SURE")
                store.close()
                store=Store(path,lambda:1001)
                self.assertEqual(store.get(aid)["questions"][0],snap)
                self.assertEqual(store.get(aid)["answers"]["0"],q["correct"])
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                self.assertIn("Attempt letters",results(store.get(aid),translations=translations))
                row=pair_report({p["id"]:p},items,store.history(),1002)[0]
                self.assertTrue(row["first_confident_pair"])
                self.assertEqual(row["correct"],1)
                # A pre-permutation attempt retains its exact original scoring.
                with store.db:
                    store.db.execute("UPDATE attempt SET questions=? WHERE id=?",(json.dumps([q]),aid))
                old=store.get(aid)
                self.assertNotIn(FIELD,old["questions"][0])
                self.assertEqual(score(old)["correct"],1)
                self.assertNotIn("Attempt letters",results(old,translations=translations))
            finally:store.close()

    def test_canonical_revision_admission_and_legacy_resume(self):
        items,_=load_bank()
        q=next(q for q in items if len(q["correct"])>1)
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                old=store.start(0,[q])
                self.assertNotIn(FIELD,store.get(old)["questions"][0])
                store.permutation_admission={q["id"]:revision(q)}
                self.assertNotIn(FIELD,store.get(old)["questions"][0])
                with patch("answer_permutation.SystemRandom",return_value=FixedShuffle(list(reversed(sorted(q["options"]))))):
                    aid=store.start(0,[q])
                snap=store.get(aid)["questions"][0]
                self.assertIn(FIELD,snap)
                self.assertEqual(revision(snap),revision(q))
                store.save(aid,0,canonical_choices(snap,display_choices(snap,q["correct"])),confidence="SURE")
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                changed={**q,"prompt":q["prompt"]+" changed"}
                aid2=store.start(0,[changed])
                self.assertNotIn(FIELD,store.get(aid2)["questions"][0])
            finally:store.close()
