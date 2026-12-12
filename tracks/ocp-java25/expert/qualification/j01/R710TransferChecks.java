public class R710TransferChecks {
    static int passed;
    static void check(String id, Object actual, Object expected) {
        if (!java.util.Objects.equals(actual, expected)) throw new AssertionError(id + ": " + actual + " != " + expected);
        System.out.println(id + " PASS");
        passed++;
    }
    static String failure(Runnable operation) {
        try { operation.run(); return "none"; }
        catch (RuntimeException e) { return e.getClass().getSimpleName(); }
    }
    public static void main(String[] args) {
        StringBuilder b=new StringBuilder("a"); StringBuilder alias=b.append("b"); alias.reverse();
        check("J01-026",b.toString(),"ba");
        check("J01-030",failure(()->{long x=Math.addExact(Integer.MAX_VALUE,1);}),"ArithmeticException");
        Integer nil=null;
        check("J01-031",failure(()->{Object result=true?nil:0;}),"NullPointerException");
        int i=3;i=++i + ++i;
        check("J01-033",i+++":"+i,"9:10");
        check("J01-034",(1.0/0.0)+":"+(1.0/-0.0),"Infinity:-Infinity");
        final String a=new String("a"); String d=a+"b";
        check("J01-035","ab"==d,false);
        check("J01-056",failure(()->{Long n=null;System.out.print((n==1)+":"+n.equals(1));}),"NullPointerException");
        check("J01-068","Java".substring(4).length()+"Java".substring(2,3),"0v");
        check("J01-070","\u00a0".strip().length(),1);
        StringBuilder r=new StringBuilder("abcd");r.reverse();String snapshot=r.substring(1,3);
        check("J01-075",snapshot+":"+r,"cb:dcba");
        System.out.println("R7.10 total: "+passed);
    }
}
