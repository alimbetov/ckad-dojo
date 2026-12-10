import java.util.*;

public class R722TransferChecks {
    static int passed;
    static void check(String id, Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) throw new AssertionError(id + ": " + actual + " != " + expected);
        System.out.println(id + " PASS");
        passed++;
    }
    static String failure(Runnable action) {
        try { action.run(); return "none"; }
        catch (RuntimeException e) { return e.getClass().getSimpleName(); }
    }
    public static void main(String[] args) {
        { var m=new HashMap<String,Integer>();m.merge("x",2,Integer::sum);m.merge("x",3,(a,b)->null);check("J05-077",String.valueOf(m.get("x")),"null"); }
        { var q=new ArrayDeque<Integer>();check("J05-080",failure(()->{int n=q.poll();System.out.print(n);}),"NullPointerException"); }
        { var a=new ArrayList<>(List.of("b","aa","c"));a.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.reverseOrder()));check("J05-086",a.toString(),"[c, b, aa]"); }
        { var a=new ArrayList<>(List.of("b","aa","c"));a.sort(Comparator.comparingInt(String::length).reversed().thenComparing(Comparator.naturalOrder()).reversed());check("J05-087",a.toString(),"[c, b, aa]"); }
        { var a=new ArrayList<>(List.of("b","aa","c"));a.sort(Comparator.comparingInt(String::length).reversed().thenComparing(Comparator.naturalOrder()));check("J05-088",a.toString(),"[aa, b, c]"); }
        { var a=new TreeSet<String>(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()));a.add("a");a.add("b");check("J05-089",a.size(),2); }
        { var a=new ArrayList<>(List.of(1,2,3));var b=a.reversed();b.set(2,9);check("J05-092",a.toString(),"[9, 2, 3]"); }
        { var a=new ArrayList<>(List.of(1,2));a.reversed().addLast(3);check("J05-093",a.toString(),"[3, 1, 2]"); }
        { var s=new LinkedHashSet<>(List.of(1,2,3));s.add(3);check("J05-096",s.toString(),"[1, 2, 3]"); }
        { var s=new TreeSet<>(List.of(1,2));s.add(3);check("J05-097",s.toString(),"[1, 2, 3]"); }
        { var m=new LinkedHashMap<String,Integer>();m.put("a",1);m.put("b",2);m.put("b",3);check("J05-098",m.firstEntry().getKey()+":"+m.lastEntry().getKey(),"a:b"); }
        { var m=new LinkedHashMap<String,Integer>();m.put("a",1);m.entrySet().iterator().next().setValue(2);check("J05-100",m.get("a"),2); }
        System.out.println("R7.22 total: "+passed);
    }
}
