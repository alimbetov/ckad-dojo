"""Conservative presentation-only formatting for compact single-line Java.

This is not a Java parser or source rewriter. Existing multiline code, comments,
text blocks, Unicode escapes and unsupported lexical forms are left untouched.
The original source is always available to the learner.
"""
import re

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

def format_java(source):
    if "\n" in source or "\r" in source or '"""' in source or "\\u" in source:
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
