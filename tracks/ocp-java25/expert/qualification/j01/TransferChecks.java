public class TransferChecks {
  static int passed;
  static void check(String id, Object actual, Object expected) {
    if (!java.util.Objects.equals(actual, expected)) throw new AssertionError(id+": "+actual+" != "+expected);
    System.out.println(id+" PASS"); passed++;
  }
  static String f(byte n){return "B";} static String f(int n){return "I";}
  public static void main(String[] args) {
    check("J01-022", new String("ab").intern()=="ab",true);
    int i=0;int[] a={10,20};a[i++] += ++i; check("J01-032",a[0]+":"+a[1]+":"+i,"12:20:2");
    StringBuilder x=new StringBuilder("ab"), y=new StringBuilder(x.append("c")); String snapshot=y.toString(); x.setCharAt(0,'X');y.deleteCharAt(2);check("J01-039",x+":"+y+":"+snapshot,"Xbc:ab:abc");
    byte b=1;final int n=2;var v=true?b:2;var w=true?b:n;check("J01-040",f(v)+f(w),"BB");
    check("J01-046",(int)(double)16_777_217,16_777_217);
    check("J01-047",1L<<-1,Long.MIN_VALUE);
    check("J01-067","ababa".indexOf("aba",3),-1);
    check("J01-072",java.util.Arrays.asList("a,,b,".split(",",2)),java.util.List.of("a",",b,"));
    check("J01-078",Math.floorDiv(7,-3)+":"+Math.floorMod(7,-3),"-3:-2");
    check("J01-079",Math.round(-2.6),-3L);
    System.out.println("Total: "+passed);
  }
}
