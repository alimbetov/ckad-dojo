import unittest
import tempfile
from pathlib import Path
from bank import load_bank,practice_forms,audit
from engine import Store,score,DURATION
from app import question,results,make_server
class SimulatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,cls.cases=load_bank()
        cls.forms=practice_forms(cls.items)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.now=1000
        self.store=Store(Path(self.tmp.name)/"test.db",lambda:self.now)
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def start(self):return self.store.start(1,self.forms[0])
    def test_inventory(self):
        self.assertEqual(len(self.items),1000)
        self.assertEqual(self.cases,1170)  # 1148 + 20 standard matrix + 2 isolated preview probes
        self.assertEqual(len({q["id"] for f in self.forms for q in f}),250)
        self.assertEqual([len(f) for f in self.forms],[50]*5)
        self.assertEqual(audit(self.items,self.cases)["independent_reviewed"],0)
    def test_perfect_and_resume(self):
        id=self.start()
        for i,q in enumerate(self.forms[0]):self.assertTrue(self.store.save(id,i,q["correct"],i==2))
        self.assertIn(2,self.store.get(id)["flags"])
        self.assertEqual(score(self.store.finish(id))["correct"],50)
        self.assertFalse(self.store.save(id,0,[]))
    def test_expiration(self):
        id=self.start();self.now+=DURATION
        self.assertFalse(self.store.save(id,0,self.forms[0][0]["correct"]))
        a=self.store.get(id);self.assertEqual(a["finished"],a["deadline"]);self.assertEqual(score(a)["correct"],0)
    def test_exact_set(self):
        f=next(f for f in self.forms if any(len(q["correct"])>1 for q in f))
        id=self.store.start(1,f);i=next(i for i,q in enumerate(f) if len(q["correct"])>1)
        self.store.save(id,i,f[i]["correct"][:-1])
        self.assertEqual(score(self.store.finish(id))["correct"],0)
    def test_invalid_selection(self):
        id=self.start()
        with self.assertRaises(ValueError):self.store.save(id,0,["Z"])
    def test_review_hidden(self):
        id=self.start();a=self.store.get(id)
        html=question(a,0,"test",self.now)
        self.assertNotIn("Explanation (English)</h3>",html)
        self.assertNotIn("Correct:",html)
        with self.assertRaises(ValueError):score(a)
        self.assertIn("Пояснение (Русский)",results(self.store.finish(id)))
    def test_loopback(self):
        s=make_server(self.store,self.forms,0)
        try:self.assertEqual(s.server_address[0],"127.0.0.1")
        finally:s.server_close()
if __name__=="__main__":unittest.main()
