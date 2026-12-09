"""Presentation-only formatting regression tests."""
import unittest
from html import escape
from code_display import format_java,lex,numbered_code,block_presentation,segments
from html.parser import HTMLParser
from app import prompt_html
from bank import load_bank
from learning import revision

SAMPLE="final int a=1,b=1+0;switch(1){case a:break;case b:break;}"
EXPECTED="final int a = 1, b = 1 + 0;\n\nswitch (1) {\n    case a: break;\n    case b: break;\n}"

class _CodeText(HTMLParser):
    def __init__(self):
        super().__init__();self.in_pre=False;self.current=[];self.values=[]
    def handle_starttag(self,tag,attrs):
        if tag=="pre":self.in_pre=True;self.current=[]
    def handle_endtag(self,tag):
        if tag=="pre":self.values.append("".join(self.current));self.in_pre=False
    def handle_data(self,data):
        if self.in_pre:self.current.append(data)

def code_texts(html):
    p=_CodeText();p.feed(html);return p.values

class CodeDisplayTests(unittest.TestCase):
    def test_compact_switch(self):
        self.assertEqual(format_java(SAMPLE),EXPECTED)
    def test_original_and_escaped_render(self):
        source='if(a<2){System.out.print("<script>");}'
        html=prompt_html("\x60\x60\x60java\n"+source+"\n\x60\x60\x60")
        self.assertIn("Original source",html)
        self.assertIn("source-formatted",html)
        self.assertEqual(code_texts(html)[-1],source)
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
                       'int \\u0061=1;','if(true){','int café=1;'):
            self.assertEqual(format_java(source),source)
        html=prompt_html("\x60\x60\x60bash\nif true;then echo ok;fi\n\x60\x60\x60")
        self.assertNotIn("Original source",html)
    def test_canonical_bank_not_mutated(self):
        items,_=load_bank();before=[revision(q) for q in items]
        for q in items:prompt_html(q["prompt"])
        self.assertEqual([revision(q) for q in items],before)

    def test_multiline_and_line_sensitive(self):
        source="class X {\nint a=1;int b=2;\n}"
        out=format_java(source)
        self.assertEqual(out,"class X {\n    int a = 1;\n    int b = 2;\n}")
        for context in ("What happens at line 2?","What happens at line 12?","line (10)","строка 12"):
            self.assertEqual(block_presentation(source,"java",context)[0],source)
    def test_highlight_exact_text_and_numbers(self):
        for lang,source in (("java",'/* a\n b */\nString s="<script>";\n'),("sql","SELECT 'x' FROM t;"),("xml",'<a x="1"/>'),("sh","javac --release 25 Test.java"),("unknown","<x>")):
            self.assertEqual("".join(t for t,_ in segments(source,lang)),source)
            html="<pre><code>"+numbered_code(source,lang)+"</code></pre>"
            self.assertEqual(code_texts(html),[source])
            self.assertEqual(html.count('data-line='),source.count("\n")+1)
            self.assertNotIn("<script>",html)
    def test_inline_explanation(self):
        html=prompt_html("Try `List<String>`.\n\n### Transfer\n\n```java\n"+SAMPLE+"\n```")
        self.assertIn('<code class="inline-code">List&lt;String&gt;</code>',html)
        self.assertIn("<h4>Transfer</h4>",html)
        self.assertEqual(code_texts(html),[EXPECTED,SAMPLE])
