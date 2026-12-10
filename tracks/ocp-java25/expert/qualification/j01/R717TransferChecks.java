public class R717TransferChecks {
    static int passed;
    static void check(String id, Object actual, Object expected) {
        if (!java.util.Objects.equals(actual, expected)) throw new AssertionError(id + ": " + actual + " != " + expected);
        System.out.println(id + " PASS");
        passed++;
    }
    public static void main(String[] args) {
        check("J01-001", -7 / 2, -3);
        check("J01-002", -7 % -3, -1);
        boolean overflow = false;
        try { Math.multiplyExact(2_000_000_000, 2); }
        catch (ArithmeticException e) { overflow = true; }
        check("J01-006", overflow, true);
        check("J01-007", (int)-0.9, 0);
        int i=2; int x=++i + i++;
        check("J01-008", x+":"+i, "6:4");
        int n=0; boolean b=true && (++n>0);
        check("J01-009", b+":"+n, "true:1");
        n=0; b=false | (++n>0);
        check("J01-010", b+":"+n, "true:1");
        check("J01-011", 1 << -1, Integer.MIN_VALUE);
        check("J01-012", -1 >>> 2, 1073741823);
        Integer nil=null; Integer boxed=nil;
        check("J01-013", boxed, null);
        System.out.println("R7.17 total: "+passed);
    }
}
