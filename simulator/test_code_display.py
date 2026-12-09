"""Presentation-only formatting regression tests."""
import unittest
from html import escape
from code_display import format_java,lex
from app import prompt_html
from bank import load_bank
from learning import revision

SAMPLE="final int a=1,b=1+0;switch(1){case a:break;case b:break;}"
EXPECTED="final int a = 1, b = 1 + 0;\n\nswitch (1) {\n    case a: break;\n    case b: break;\n}"

class CodeDisplayTests(unittest.TestCase):
    def test_compact_switch(self):
        self.assertEqual(format_java(SAMPLE),EXPECTED)
    def test_original_and_escaped_render(self):
        source='if(a<2){System.out.print("<script>");}'
        html=prompt_html("\x60\x60\x60java\n"+source+"\n\x60\x60\x60")
        self.assertIn("Original source",html)
        self.assertIn("source-formatted",html)
        self.assertIn(escape(source,quote=True),html)
        self.assertNotIn("<script>",html)
    def test_for_header_and_lambda_block(self):
        source="for(int i=0;i<3;i++){Runnable r=()->{System.out.print(1);};r.run();}"
        out=format_java(source)
        self.assertIn("for (int i = 0;i<3;i++) {",out)
        self.assertIn("        System.out.print(1);",out)
        self.assertEqual([x[0] for x in lex(source)],[x[0] for x in lex(out)])
    def test_literals_and_operator_preservation(self):
        source='String s="a;{  }";char c=\';\';int x=1+ +2;int y=0x1.2p-3;'
        out=format_java(source)
        self.assertIn('"a;{  }"',out)
        self.assertIn("0x1.2p-3",out)
        self.assertEqual([x[0] for x in lex(source)],[x[0] for x in lex(out)])
    def test_conservative_fallback(self):
        for source in ('int a=1; // comment','int a=1;/*comment*/','String s="""\n x\n""";',
                       'int \\u0061=1;','int a=1;\nint b=2;','if(true){','int café=1;'):
            self.assertEqual(format_java(source),source)
        html=prompt_html("\x60\x60\x60bash\nif true;then echo ok;fi\n\x60\x60\x60")
        self.assertNotIn("Original source",html)
    def test_canonical_bank_not_mutated(self):
        items,_=load_bank();before=[revision(q) for q in items]
        for q in items:prompt_html(q["prompt"])
        self.assertEqual([revision(q) for q in items],before)
