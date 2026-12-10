"""Isolated J01 transfer checks. J01-014 is a representative observation, not a proof of the JLS guarantee."""
import subprocess
import tempfile
from pathlib import Path

# suffix, class members, main body, exact stdout, expected javac diagnostic
CASES = [
    ('014', '', 'Integer a=128,b=128;System.out.print(a.equals(b));', 'true', None),
    ('036', 'static void f(Integer n){System.out.print("I");}static void f(int... n){System.out.print("V");}', 'f(1);f(Integer.valueOf(1));f();', 'IIV', None),
    ('037', 'static void f(short n){}', 'f(1);', None, 'compiler.err.cant.apply.symbol'),
    ('038', 'static int side(){System.out.print("S");return 1;}', 'int[] a=new int[0];try{a[0]=side();}catch(ArrayIndexOutOfBoundsException e){System.out.print("N");}try{a[0]+=side();}catch(ArrayIndexOutOfBoundsException e){System.out.print("N");}', 'SNN', None),
    ('041', '', 'Integer x=null,y=0;System.out.print(x==y);System.out.print(":"+(x!=null && x==0));System.out.print(":"+(x==Integer.valueOf(0)));', 'false:false:false', None),
    ('042', '', 'try{Math.absExact(Integer.MIN_VALUE);System.out.print("missing");}catch(ArithmeticException e){System.out.print(e.getClass().getSimpleName());}', 'ArithmeticException', None),
    ('044', '', 'int n=(int)2147483648L;System.out.print(n);', '-2147483648', None),
    ('050', '', 'int n=-7;n=n*0.5;', None, 'compiler.err.prob.found.req'),
    ('051', '', 'int k=127;Byte b=k;', None, 'compiler.err.prob.found.req'),
    ('052', '', 'Number n=1;System.out.print(n.getClass().getSimpleName());', 'Integer', None),
    ('058', 'static void f(double x){System.out.print("D");}', 'Integer a=1;Double b=2.0;f(true?a:b);f(a);', 'DD', None),
    ('059', '', 'int[] a={1,2,3};System.out.print(a.length);', '3', None),
    ('060', '', 'var s=(String)null;s=42;', None, 'compiler.err.prob.found.req'),
    ('061', '', 'int n;boolean b=Boolean.parseBoolean("true");if(b&&((n=5)>0)){System.out.print(n);}System.out.print(n);', None, 'compiler.err.var.might.not.have.been.initialized'),
    ('062', '', 'int n;boolean b=Boolean.parseBoolean("true");if(b&&((n=5)>0)){System.out.println(n);}', '5\n', None),
    ('066', '', 'System.out.print((Object)null);', 'null', None),
    ('069', '', 'String search=".",replacement="$";System.out.print("a.b.".replaceAll(java.util.regex.Pattern.quote(search),java.util.regex.Matcher.quoteReplacement(replacement)));', 'a$b$', None),
    ('076', '', 'String s="""\n    A\n    B\n    """;System.out.println(s.replace("\\n","#"));', 'A#B#\n', None),
    ('077', '', 'String s="""\n    X\n    """;System.out.println(s.length()+":"+(int)s.charAt(1));', '2:10\n', None),
    ('080', 'static void f(int a,int b){System.out.print("F");}static int g(){System.out.print("G");return 1;}', 'Integer x=Integer.valueOf(1);try{f(x,g());}catch(NullPointerException e){System.out.print("N");}int i=2;i+=(i=5);System.out.print(":"+i);', 'GF:7', None),
]


def main():
    subprocess.run(['java', '-version'], check=True, timeout=30)
    subprocess.run(['javac', '-version'], check=True, timeout=30)
    for suffix, members, body, expected, diagnostic in CASES:
        label = 'J01-' + suffix
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / 'Test.java').write_text('class Test {\n' + members + '\npublic static void main(String[] args) {\n' + body + '\n}}\n', encoding='utf-8')
            result = subprocess.run(['javac', '-XDrawDiagnostics', 'Test.java'], cwd=path, capture_output=True, text=True, timeout=30)
            if diagnostic:
                assert result.returncode == 1 and diagnostic in result.stderr, (label, result.returncode, result.stderr)
            else:
                assert result.returncode == 0, (label, result.stderr)
                run = subprocess.run(['java', '-cp', str(path), 'Test'], cwd=path, capture_output=True, text=True, timeout=30)
                assert run.returncode == 0 and run.stdout == expected, (label, run.returncode, run.stdout, run.stderr)
            print(label + ' PASS')
    print('R7.19 total: ' + str(len(CASES)))


if __name__ == '__main__':
    main()
