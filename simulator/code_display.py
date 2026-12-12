"""Local lexical presentation; no source, key or snapshot mutation.

Java formatting is conservative and never used as executable qualification input.
Comments, text blocks, Unicode escapes and unsupported forms preserve whitespace.
Non-Java blocks are highlighted where recognized, never rewritten.
"""
import re
from html import escape
from collections import Counter

# Longest operators first. Do not split compound operators or numeric literals.
LEX=re.compile(r''' "(?:\\.|[^"\\])*" | '(?:\\.|[^'\\])*' |
    (?:0[xX][0-9a-fA-F_]+(?:\.[0-9a-fA-F_]*)?[pP][+-]?[0-9_]+[fFdD]?|
       0[xX][0-9a-fA-F_]+[lL]?|0[bB][01_]+[lL]?|
       (?:[0-9][0-9_]*(?:\.[0-9_]*)?|\.[0-9][0-9_]*)(?:[eE][+-]?[0-9_]+)?[fFdDlL]?) |
    [A-Za-z_$][A-Za-z0-9_$]* |
    >>>=|>>=|<<=|>>>|>>|<<|\.\.\.|::|->|\+\+|--|&&|\|\||==|!=|<=|>=|
    \+=|-=|\*=|/=|%=|&=|\|=|\^= |
    [(){}\[\];,.?:@=+\-*/%&|^!~<>]
    ''',re.X)
SPACE=re.compile(r"[ \t]+")
CONTROL={"if","for","while","switch","catch","synchronized","try"}
SPACED={"=","+","==","!=","&&","||","+=","-=","*=","/=","%=","->"}

def lex(text):
    """Return all recognized tokens, or None on unsupported input."""
    out=[];pos=0
    while pos<len(text):
        if text[pos] in " \t\r\n":
            pos+=1;continue
        m=LEX.match(text,pos)
        if not m:return None
        out.append((m.group(),m.start(),m.end()))
        pos=m.end()
    return out

def format_java(source,preserve_layout=False):
    if preserve_layout or "\r" in source or '"""' in source or "\\u" in source:
        return source
    # Deliberately decline comment-like sequences even inside string literals.
    if "//" in source or "/*" in source or "*/" in source:return source
    parsed=lex(source)
    if not parsed or not any(t in (";","{","}") for t,_,_ in parsed):return source
    # Preserve original token adjacency unless a known structural boundary is edited.
    lines=[];line="";depth=0;paren=0;bracket=0;frames=[];last=None;end=0
    def flush():
        nonlocal line
        if line.strip():lines.append("    "*depth+line.strip())
        line=""
    for idx,(tok,start,stop) in enumerate(parsed):
        gap=source[end:start]
        next_tok=parsed[idx+1][0] if idx+1<len(parsed) else None
        if "\n" in gap:
            flush()
            if gap.count("\n")>1 and lines and lines[-1]!="":lines.append("")
            gap=""
        if tok=="}":
            if not frames:return source
            flush()
            if (paren,bracket)!=frames.pop():return source
            depth-=1
        if line:
            if last in SPACED or tok in SPACED or last in (",",":") or tok=="(" and last in CONTROL or tok=="{":
                gap=" "
            line+=gap+tok
        else:line=tok
        if tok=="(":paren+=1
        elif tok==")":paren-=1
        elif tok=="[":bracket+=1
        elif tok=="]":bracket-=1
        elif tok=="{":
            flush();frames.append((paren,bracket));depth+=1
        elif tok==";" and (paren,bracket)==(frames[-1] if frames else (0,0)):
            flush()
            if depth==0 and next_tok in CONTROL:lines.append("")
        elif tok=="}" and next_tok not in (";",",",")","]",".","else","catch","finally","while"):
            flush()
        if min(paren,bracket,depth)<0:return source
        last=tok;end=stop
    if frames or paren or bracket:return source
    flush()
    formatted="\n".join(lines)
    check=lex(formatted)
    if check is None or [t for t,_,_ in check]!=[t for t,_,_ in parsed]:return source
    return formatted if formatted else source

# Shared Markdown lexical boundaries. Only explicit markup is interpreted.
FENCE=re.compile(r"^\x60\x60\x60([A-Za-z0-9_.+-]*)[ \t]*\n([\s\S]*?)\n\x60\x60\x60[ \t]*(?=\n|$)",re.M)
INLINE=re.compile(r"(?<!\x60)\x60([^\x60\r\n]+)\x60(?!\x60)")
LINE_SENSITIVE=re.compile(r"\b(?:lines?\s+(?:\d+|[A-Z]\b)|line\s*\(\s*\d+\s*\)|line number|line break|line terminator|source line|строк\w*\s+\d+)",re.I)
LANGS={"java":"java","jshell":"java","sql":"sql","xml":"xml","html":"xml","sh":"shell","bash":"shell","shell":"shell","powershell":"shell","cmd":"shell"}
JAVA_WORDS=set("""abstract assert boolean break byte case catch char class const continue default do double else enum extends final finally float for goto if implements import instanceof int interface long native new package private protected public return short static strictfp super switch synchronized this throw throws transient try void volatile while true false null module open opens exports requires transitive to uses provides with record sealed permits var yield when _""".split())
SQL_WORDS=set("""select from where join inner left right full outer on group by having order asc desc insert into values update set delete create table drop alter distinct union all intersect exists not in null is and or as case when then else end count sum avg min max commit rollback limit offset""".split())
SHELL_WORDS=set("java javac jshell jar javadoc jdeps jlink if then fi for do done echo cd export set".split())
# Full-source lexical matching preserves multi-line comments/text blocks.
HIGHLIGHT=re.compile(r'(?P<comment>/\*[\s\S]*?(?:\*/|$)|//[^\r\n]*)|(?P<textblock>"""[\s\S]*?(?:"""|$))|(?P<string>"(?:\\.|[^"\\\r\n])*"|\'(?:\\.|[^\'\\\r\n])*\')|(?P<number>(?<![\w$])(?:0[xX][0-9a-fA-F_]+|0[bB][01_]+|\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d[\d_]*)?)[fFdDlL]?)|(?P<word>[A-Za-z_$][\w$]*)')
XML_HIGHLIGHT=re.compile(r'(?P<comment><!--[\s\S]*?(?:-->|$))|(?P<string>"[^"]*"|\'[^\']*\')|(?P<tag></?[\w:.-]+|/?>)|(?P<word>[A-Za-z_:][\w:.-]*(?=\s*=))')
SHELL_HIGHLIGHT=re.compile(r'(?P<string>"(?:\\.|[^"\\])*"|\'[^\']*\')|(?P<comment>#[^\n]*)|(?P<flag>--?[A-Za-z][\w-]*)|(?P<word>[A-Za-z_$][\w$]*)')
SQL_HIGHLIGHT=re.compile(r"(?P<comment>--[^\n]*|/\*[\s\S]*?(?:\*/|$))|(?P<string>'(?:''|[^'])*'|\"(?:\"\"|[^\"])*\")|(?P<number>\b\d+(?:\.\d+)?)|(?P<word>[A-Za-z_][\w$]*)")

def escaped(s):
    # Numeric CR entity prevents HTML parser newline normalization of literal CR.
    return escape(s,quote=True).replace("\r","&#13;")

def segments(source,language):
    """Yield exact text spans with presentation-only lexical classes."""
    kind=LANGS.get(language.lower())
    if not kind or kind=="java" and "\\u" in source:
        yield source,None;return
    pattern={"java":HIGHLIGHT,"xml":XML_HIGHLIGHT,"shell":SHELL_HIGHLIGHT,"sql":SQL_HIGHLIGHT}[kind]
    last=0
    for m in pattern.finditer(source):
        if m.start()>last:yield source[last:m.start()],None
        word=m.group();group=m.lastgroup
        if group=="word":
            cls=("kw" if (kind=="java" and word in JAVA_WORDS or kind=="sql" and word.lower() in SQL_WORDS
                or kind=="shell" and word in SHELL_WORDS) else "attr" if kind=="xml" else None)
        else:cls={"comment":"comment","textblock":"string","string":"string","number":"number","tag":"kw","flag":"attr"}[group]
        yield word,cls;last=m.end()
    if last<len(source):yield source[last:],None

def token_html(text,cls):
    s=escaped(text)
    return f'<span class="tok-{cls}">{s}</span>' if cls and s else s

def numbered_code(source,language):
    lines=[[]]
    for text,cls in segments(source,language):
        for i,part in enumerate(text.split("\n")):
            if i:lines.append([])
            if part:lines[-1].append(token_html(part,cls))
    return "\n".join(f'<span class="code-line" data-line="{i}">{"".join(line)}</span>' for i,line in enumerate(lines,1))

def block_presentation(source,language,context=""):
    if language.lower()!="java":return source,"NON_JAVA_PRESERVED"
    if LINE_SENSITIVE.search(context):return source,"LINE_SENSITIVE_PRESERVED"
    if any(x in source for x in ('"""',"\\u","//","/*","*/","\r")):return source,"LEXICALLY_SENSITIVE_PRESERVED"
    result=format_java(source)
    if result!=source:return result,"FORMATTED"
    if lex(source) is None:return source,"UNSUPPORTED_PRESERVED"
    return source,"UNCHANGED"

def block_html(source,language,context=""):
    formatted,status=block_presentation(source,language,context)
    label=escaped(language)
    def pre(value,cls):
        return f'<pre class="{cls}" tabindex="0"><code>{numbered_code(value,language)}</code></pre>'
    if formatted!=source:
        return (f'<div class="code-frame"><div class="code-label"><span>{label} · formatted view</span>'
                '<label class="code-original-toggle"><input type="checkbox"> Original source</label></div>'
                +pre(formatted,"source-formatted")+pre(source,"source-original")+"</div>")
    return f'<div class="code-frame"><div class="code-label">{label} · original layout</div>'+pre(source,"source-unchanged")+"</div>"

def inline_html(text):
    # Do not guess which unmarked words are code or change the text of inline snippets.
    out=[];last=0
    for m in INLINE.finditer(text):
        out.append(escaped(text[last:m.start()]))
        out.append('<code class="inline-code">'+escaped(m[1])+'</code>');last=m.end()
    out.append(escaped(text[last:]))
    return "".join(out)

def text_inventory(text):
    counts=Counter();last=0
    for m in FENCE.finditer(text):
        counts["inline"]+=len(INLINE.findall(text[last:m.start()]))
        lang=(m[1] or "code").lower()
        counts["blocks"]+=1;counts["language:"+lang]+=1
        _,status=block_presentation(m[2],lang,text)
        counts[status]+=1;last=m.end()
    counts["inline"]+=len(INLINE.findall(text[last:]))
    # Explicit unmatched fence markers are reported, never silently rewritten.
    remaining=FENCE.sub("",text)
    counts["unmatched_fence_markers"]+=len(re.findall(r"(?m)^\x60\x60\x60",remaining))
    return counts
