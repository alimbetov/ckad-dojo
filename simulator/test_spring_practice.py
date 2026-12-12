import tempfile
import unittest
from pathlib import Path
from catalog import spring_seed
from spring_practice import SpringPractice, answer_choices, answer_correct

class SpringPracticeTests(unittest.TestCase):
    def test_persistence_and_isolation(self):
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/"a.sqlite3"
            a=SpringPractice(p);b=SpringPractice(Path(root)/"b.sqlite3")
            try:
                seed=spring_seed();aid=a.start(seed)
                self.assertEqual(a.start(seed),aid)
                with self.assertRaises(KeyError):b.get(aid)
                with self.assertRaises(KeyError):b.finish(aid,0,{})
                with self.assertRaises(ValueError):a.finish(aid,1,{})
                f={"q"+str(i):[str(k) for k in q["correct"]] for i,q in enumerate(seed)}
                a.finish(aid,0,f)
                self.assertEqual(a.score(a.get(aid)),len(seed))
                with self.assertRaises(ValueError):a.finish(aid,0,f)
            finally:a.close();b.close()
            a=SpringPractice(p)
            try:self.assertEqual(a.score(a.get(aid)),len(seed))
            finally:a.close()

    def test_exact_set_and_legacy_compatibility(self):
        seed=spring_seed()
        single=next(q for q in seed if len(q["correct"])==1)
        multi=next(q for q in seed if len(q["correct"])>1)
        self.assertTrue(answer_correct(single,single["correct"][0]))
        self.assertFalse(answer_correct(multi,multi["correct"][0]))
        self.assertTrue(answer_correct(multi,list(reversed(multi["correct"]))))
        self.assertFalse(answer_correct(multi,[*multi["correct"],multi["correct"][0]]))
        self.assertEqual(answer_choices(None),())
        wrong=next(k for k in range(len(multi["options"]["en"])) if k not in multi["correct"])
        with tempfile.TemporaryDirectory() as root:
            p=Path(root)/"multi.sqlite3"
            store=SpringPractice(p)
            try:
                for selection,expected in ((list(reversed(multi["correct"])),1),([multi["correct"][0]],0),([*multi["correct"],wrong],0),([],0)):
                    aid=store.start([single,multi])
                    f={"q0":[str(single["correct"][0])],"q1":[str(k) for k in selection]}
                    for invalid in ([str(multi["correct"][0])]*2,["999"],["-1"]):
                        with self.assertRaises(ValueError):store.finish(aid,0,{**f,"q1":invalid})
                        self.assertFalse(store.get(aid)["finished"])
                    if not selection:f.pop("q1")
                    store.finish(aid,0,f)
                    result=store.get(aid)
                    self.assertEqual(result["answers"]["0"],single["correct"][0])
                    self.assertEqual(result["answers"]["1"],sorted(selection))
                    self.assertEqual(store.score(result),1+expected)
                    from mastery_zones import spring_evidence,metrics
                    m=metrics(spring_evidence([single,multi],[result])["rows"])
                    self.assertEqual(m["latest"],1+expected)
                    self.assertEqual(m["answered"],1+bool(selection))
                    with self.assertRaises(ValueError):store.finish(aid,0,f)
            finally:store.close()
            reopened=SpringPractice(p)
            try:self.assertEqual(len(reopened.history()),4)
            finally:reopened.close()
