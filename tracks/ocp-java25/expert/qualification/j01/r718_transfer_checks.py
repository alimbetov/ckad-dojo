"""Execute isolated J01 transfer variants; fail on unexpected compiler or runtime outcomes."""
import subprocess
import tempfile
from pathlib import Path

# ID, main body, expected output, required javac diagnostic (for negative cases).
CASES = [
    ('003', 'final byte b=127; byte c=b+1;', None, 'compiler.err.prob.found.req'),
    ('004', 'byte b=127; b=b+1;', None, 'compiler.err.prob.found.req'),
    ('005', 'final int n=Integer.parseInt("12"); byte z=n;', None, 'compiler.err.prob.found.req'),
    ('015', 'Integer a=1000,b=1000; System.out.print(a.intValue()==b.intValue());', 'true', None),
    ('016', 'System.out.print(Long.valueOf(5).equals(Long.valueOf(5)));', 'true', None),
    ('017', 'var f=()->42;', None, 'compiler.err.cant.infer.local.var.type'),
    ('018', 'var x=1; x=(int)1.5; System.out.print(x);', '1', None),
    ('019', 'int x; if(args.length>0)x=1; System.out.print(x);', None, 'compiler.err.var.might.not.have.been.initialized'),
    ('020', 'String s="Java"; String old=s; s=s.concat("25"); System.out.print(old+":"+s);', 'Java:Java25', None),
    ('029', 'String s="""\n    A\n    B"""; System.out.print(s.length());', '3', None),
]


def main():
    subprocess.run(['java', '-version'], check=True, timeout=30)
    subprocess.run(['javac', '-version'], check=True, timeout=30)
    for suffix, body, expected, diagnostic in CASES:
        label = 'J01-' + suffix
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / 'Test.java').write_text('class Test { public static void main(String[] args) {\n' + body + '\n}}\n', encoding='utf-8')
            result = subprocess.run(['javac', '-XDrawDiagnostics', 'Test.java'], cwd=path, capture_output=True, text=True, timeout=30)
            if diagnostic:
                assert result.returncode == 1 and diagnostic in result.stderr, (label, result.returncode, result.stderr)
            else:
                assert result.returncode == 0, (label, result.stderr)
                run = subprocess.run(['java', '-cp', str(path), 'Test'], cwd=path, capture_output=True, text=True, timeout=30)
                assert run.returncode == 0 and run.stdout == expected, (label, run.returncode, run.stdout, run.stderr)
            print(label + ' PASS')
    print('R7.18 total: ' + str(len(CASES)))


if __name__ == '__main__':
    main()
