"""Published exact variant pilot, never independent readiness."""
import tempfile
import unittest
from pathlib import Path
from bank import load_bank
from knowledge import load_interactive_pairs,load_pairs,configuration,TRANSFER_FORM,pair_report,exact_outcome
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
        self.assertEqual(len(self.pairs),749)
        self.assertEqual(len({p["source"]["id"] for p in self.pairs.values()}),740)
        pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]=="J10"]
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
    def test_j09_inventory_and_worker_exception(self):
        pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]=="J09"]
        self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-J09-%03d"%n for n in range(1,91)})
        self.assertEqual(len(pilot),90)
        q=self.pairs["TRANSFER-EXACT-J09-075"]["variant"]
        self.assertEqual(q["options"][q["correct"][0]],"Uncaught worker exception: NullPointerException; main completes; no stdout")
        self.assertEqual(exact_outcome({"compile":False}),"Compilation fails")
        self.assertEqual(exact_outcome({"compile":True,"stdout":"X","exception":"IllegalStateException"}),'Uncaught main exception: IllegalStateException; stdout: "X"')
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                p=self.pairs["TRANSFER-EXACT-J09-075"]
                aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                html=question(store.get(aid),0,"token",1000,load_translations([q]))
                self.assertIn("Что произойдёт",html)
                self.assertNotIn(q["en"],html)
                self.assertNotIn(q["ru"],html)
                store.save(aid,0,q["correct"],confidence="SURE")
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                self.assertIsNone(score(store.get(aid))["threshold"])
            finally:store.close()
    def test_j05_compile_runtime_and_output(self):
        pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]=="J05"]
        self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-J05-%03d"%n for n in range(1,101)})
        self.assertEqual(len(pilot),100)
        for n,expected in [(15,"Compilation fails"),(14,"Uncaught main exception: UnsupportedOperationException; no stdout"),(1,'Output: "1"'),(4,"Normal completion; no output")]:
            q=self.pairs["TRANSFER-EXACT-J05-%03d"%n]["variant"]
            self.assertEqual(q["options"][q["correct"][0]],expected)
        p=self.pairs["TRANSFER-EXACT-J05-015"];q=p["variant"]
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                html=question(store.get(aid),0,"token",1000,load_translations([q]))
                self.assertIn("Ошибка компиляции",html)
                self.assertNotIn(q["ru"],html)
                store.save(aid,0,q["correct"],confidence="SURE")
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                self.assertIsNone(score(store.get(aid))["threshold"])
            finally:store.close()
    def test_j06_streams_outcomes(self):
        pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]=="J06"]
        self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-J06-%03d"%n for n in range(1,111)})
        for n,expected in [(19,"Compilation fails"),(24,"Uncaught main exception: NullPointerException; no stdout"),(36,'Output: "[2, 4, 6]"'),(56,"Normal completion; no output"),(101,'Output: "[[1, 2, 3], [4, 5]]"')]:
            q=self.pairs["TRANSFER-EXACT-J06-%03d"%n]["variant"]
            self.assertEqual(q["options"][q["correct"][0]],expected)
        p=self.pairs["TRANSFER-EXACT-J06-101"];q=p["variant"]
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                html=question(store.get(aid),0,"token",1000,load_translations([q]))
                self.assertIn("Что произойдёт",html)
                self.assertNotIn(q["ru"],html)
                store.save(aid,0,q["correct"],confidence="SURE")
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                self.assertIsNone(score(store.get(aid))["threshold"])
            finally:store.close()
    def test_j07_j08_inventory_and_outcomes(self):
        for module in ("J07","J08"):
            pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]==module]
            self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-"+module+"-%03d"%n for n in range(1,71)})
        for identity,expected in [("J07-002","Compilation fails"),("J07-003","Normal completion; no output"),("J07-028",'Uncaught main exception: IllegalArgumentException; stdout: "CF"'),("J08-013","Uncaught main exception: DateTimeParseException; no stdout"),("J08-001",'Output: "2028-02-29"')]:
            q=self.pairs["TRANSFER-EXACT-"+identity]["variant"]
            self.assertEqual(q["options"][q["correct"][0]],expected)
        p=self.pairs["TRANSFER-EXACT-J07-028"];q=p["variant"]
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                html=question(store.get(aid),0,"token",1000,load_translations([q]))
                self.assertIn("отключёнными assertions",html)
                self.assertNotIn(q["ru"],html)
                store.save(aid,0,q["correct"],confidence="SURE")
                store.finish(aid)
                self.assertEqual(score(store.get(aid))["correct"],1)
                self.assertIsNone(score(store.get(aid))["threshold"])
            finally:store.close()
    def test_j11_j12_project_and_release_inventory(self):
        from localization import blocks
        translations=load_translations([p["variant"] for p in self.pairs.values()])
        for module,total in (("J11",70),("J12",80)):
            pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]==module]
            self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-"+module+"-%03d"%n for n in range(1,total+1)})
            for p in pilot:
                q=p["variant"]
                self.assertEqual(blocks(q["prompt"]),blocks(translations[q["id"]]["prompt_ru"]))
        for identity,expected in [("J11-005","Compilation fails"),("J11-011","Launch fails during module resolution"),("J11-055","Descriptor reports requires lib, not exports p"),("J12-012",'Release 21: Compilation fails | Release 25: Output: "6:false"'),("J12-028",'Release 25: Output: "A2"')]:
            q=self.pairs["TRANSFER-EXACT-"+identity]["variant"]
            self.assertEqual(q["options"][q["correct"][0]],expected)
        for identity in ("J11-011","J12-028"):
            p=self.pairs["TRANSFER-EXACT-"+identity];q=p["variant"]
            with tempfile.TemporaryDirectory() as tmp:
                store=Store(Path(tmp)/"db",lambda:1000)
                try:
                    aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                    html=question(store.get(aid),0,"token",1000,load_translations([q]))
                    self.assertNotIn(q["ru"],html)
                    self.assertIn("module-info.java" if identity.startswith("J11") else "Аргументы программы",html)
                    store.save(aid,0,q["correct"],confidence="SURE")
                    store.finish(aid)
                    self.assertEqual(score(store.get(aid))["correct"],1)
                    self.assertIsNone(score(store.get(aid))["threshold"])
                finally:store.close()
    def test_j01_inventory_contract_and_outcomes(self):
        pilot=[p for p in self.pairs.values() if p["classification"]=="PUBLISHED_EXACT_PRACTICE" and p["source"]["module"]=="J01"]
        self.assertEqual({p["source"]["id"] for p in pilot},{"OCP25-J01-%03d"%n for n in range(1,81)})
        for n,expected in [(1,'Output: "-3\\n"'),(3,"Compilation fails"),(6,"Uncaught main exception: ArithmeticException; no stdout"),(14,"Either true or false is permitted; identity is not guaranteed")]:
            q=self.pairs["TRANSFER-EXACT-J01-%03d"%n]["variant"]
            self.assertEqual(q["options"][q["correct"][0]],expected)
        p=self.pairs["TRANSFER-EXACT-J01-014"];q=p["variant"]
        self.assertIn("guaranteed by Java SE 25",q["prompt"])
        with tempfile.TemporaryDirectory() as tmp:
            store=Store(Path(tmp)/"db",lambda:1000)
            try:
                aid=store.start_generated(TRANSFER_FORM,[q],configuration(p))
                html=question(store.get(aid),0,"token",1000,load_translations([q]))
                self.assertIn("гарантирует Java SE 25",html)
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
