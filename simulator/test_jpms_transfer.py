"""Pure JPMS adapter qualification against all published exact fixtures."""
import json
import unittest
from bank import load_bank,TRACK
from exposure_corpus import reconstruct
from jpms_transfer import reconstruct_project,project_prompt,project_outcome
from localization import blocks

class JpmsTransferTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        items,_=load_bank()
        cls.byid={q["id"]:q for q in items}
        cls.cases=json.loads((TRACK/"expert/qualification/j11/r729-exact-transfer.json").read_text(encoding="utf-8"))["cases"]
    def test_all_published_project_variants(self):
        self.assertEqual(len(self.cases),70)
        for c in self.cases:
            with self.subTest(id=c["id"]):
                q=self.byid[c["id"]]
                files,commands=reconstruct_project(q,c)
                en=project_prompt(files,commands)
                ru=project_prompt(files,commands,"ru")
                self.assertEqual(blocks(en),blocks(ru))
                self.assertEqual(len(blocks(en)),len(files)+1)
                for name in files:self.assertIn(name,en)
                self.assertIn("\n".join(commands),en)
                sources,components,context=reconstruct(q,c)
                self.assertEqual(sources,["\n".join(v for _,v in sorted(files.items()))])
                self.assertEqual(context,"\n".join(commands))
                self.assertTrue(project_outcome(c))
    def test_outcome_classes_and_fail_closed(self):
        cases={int(c["id"][-3:]):c for c in self.cases}
        for n,expected in [(1,'Output: "7"'),(5,"Compilation fails"),(9,"Uncaught main exception: InaccessibleObjectException; no stdout"),(11,"Launch fails during module resolution"),(51,"Launch fails: no main manifest attribute"),(55,"Descriptor reports requires lib, not exports p"),(56,"Automatic module name: sample.lib"),(57,"Dependency modules: java.base, lib"),(59,"Linked modules: app, java.base, lib")]:
            self.assertEqual(project_outcome(cases[n]),expected)
        c={**cases[1],"edits":[{"file":"src/lib/module-info.java","old":"not present","replacement":"x"}]}
        with self.assertRaises(ValueError):reconstruct_project(self.byid[c["id"]],c)
        with self.assertRaises(ValueError):project_outcome({**cases[1],"expected":{"kind":"unknown"}})
