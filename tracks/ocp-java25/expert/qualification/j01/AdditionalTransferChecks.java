public class AdditionalTransferChecks {
    static int passed;
    static void check(String id, Object actual, Object expected) {
        if (!java.util.Objects.equals(actual, expected)) throw new AssertionError(id + ": " + actual + " != " + expected);
        System.out.println(id + " PASS");
        passed++;
    }
    static String exception(Runnable operation) {
        try { operation.run(); return "none"; }
        catch (IndexOutOfBoundsException e) { return "IndexOutOfBoundsException"; }
    }
    public static void main(String[] args) {
        int x=0xffffffff;
        check("J01-043", x+":"+(x>>30), "-1:-1");
        int n=1; int result=n++ ^ ++n;
        check("J01-048",result+":"+n,"2:3");
        n=0; boolean flag=false || false & (++n>0);
        check("J01-049",flag+":"+n,"false:1");
        Number nil=null; Long cast=(Long)nil;
        check("J01-054",String.valueOf(cast),"null");
        Integer a=1; Long b=1L;
        check("J01-055",a.equals(b),false);
        Number value=true?(Number)Integer.valueOf(1):(Number)Double.valueOf(2);
        check("J01-057",value.getClass(),Integer.class);
        char c='A';
        check("J01-063",c+1+":"+(c+1),"66:66");
        String s=null;
        check("J01-064",(s+"").length(),4);
        check("J01-073",exception(()->new StringBuilder("abc").delete(4,99)),"IndexOutOfBoundsException");
        StringBuilder builder=new StringBuilder("ab");builder.ensureCapacity(100);
        check("J01-074",exception(()->builder.charAt(99)),"IndexOutOfBoundsException");
        System.out.println("Additional total: "+passed);
    }
}
