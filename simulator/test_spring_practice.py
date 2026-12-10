import tempfile
import unittest
from pathlib import Path
from catalog import spring_seed
from spring_practice import SpringPractice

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
                f={"q"+str(i):[str(q["correct"][0])] for i,q in enumerate(seed)}
                a.finish(aid,0,f)
                self.assertEqual(a.score(a.get(aid)),len(seed))
                with self.assertRaises(ValueError):a.finish(aid,0,f)
            finally:a.close();b.close()
            a=SpringPractice(p)
            try:self.assertEqual(a.score(a.get(aid)),len(seed))
            finally:a.close()
