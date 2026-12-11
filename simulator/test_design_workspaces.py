import unittest
from design_workspaces import heatmap_html,code_lab_html,diff_rows,lab_pairs

def row(i,topic,level,latest=None):
    return {"id":i,"module":"J05","topic":topic,"level":level,"first":latest,"latest":latest,"answered":latest is not None}

class DesignWorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.java={"rows":[row("J05-001","Generics","L3",True),row("J05-002","Generics","L3",False),row("J05-003","Collections","L4")]}
    def test_filter_does_not_change_denominator(self):
        html=heatmap_html(self.java,None,{"module":["J05"],"topic":["Generics"],"state":["wrong"]})
        self.assertIn('Scoped questions</span><strong>2',html)
        self.assertIn('Latest accuracy</span><strong>50%',html)
        self.assertIn('1 matching questions',html)
        self.assertIn('data-question-id="J05-002"',html)
        self.assertNotIn('data-question-id="J05-001"',html)
        self.assertIn('class="heat-cell"',html)
    def test_bad_filters(self):
        for q in ({"track":["spring"]},{"state":["fake"]},{"page":["999"]},{"level":["L99"]}):
            with self.assertRaises(ValueError):heatmap_html(self.java,None,q)
    def test_exact_line_diff_and_escaping(self):
        a="int x = 1;\nSystem.out.println(x);";b="int x = 2;\nSystem.out.println(x);"
        left,right=diff_rows(a,b)
        self.assertEqual(left,[(1,"int x = 1;","removed"),(2,"System.out.println(x);","same")])
        self.assertEqual(right[0],(1,"int x = 2;","added"))
        fence="\x60"*3
        p={"source":{"id":"J05-001","module":"J05","prompt":fence+"java\n"+a+"\n"+fence},"variant":{"prompt":fence+"java\n"+b+"\n"+fence,"correct":["SECRET"]}}
        self.assertEqual(len(lab_pairs({"p":p})),1)
        html=code_lab_html({"p":p},{})
        self.assertIn('lab-line removed',html)
        self.assertIn('lab-line added',html)
        self.assertNotIn("SECRET",html)
