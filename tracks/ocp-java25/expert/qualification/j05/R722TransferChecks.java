import java.util.*;

public class R722TransferChecks {
    static int passed;
    static final Set<String> seen = new HashSet<>();
    static void check(String id, Object actual, Object expected) {
        if (!seen.add(id)) throw new AssertionError("Duplicate check: "+id);
        if (!Objects.equals(actual, expected)) throw new AssertionError(id + ": " + actual + " != " + expected);
        System.out.println(id + " PASS");
        passed++;
    }
    static String failure(Runnable action) {
        try { action.run(); return "none"; }
        catch (RuntimeException e) { return e.getClass().getSimpleName(); }
    }
    static <T> void captureSwap(List<T> a) { Collections.swap(a,0,1); }
    static <T extends Number & Comparable<T>> int compareNumbers(T a,T b) { return Integer.signum(a.compareTo(b)); }
    static <T> String pair(T a,T b) { return a+":"+b; }
    static <T extends Number> T identityNumber(T a) { return a; }
    static <T> void copyFirst(List<? extends T> src,List<? super T> dst) { dst.add(src.get(0)); }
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
        { int[] a={1,2};int[] b=a.clone();b[0]=3;check("J05-001",a[0],1); }
        { int[] a={1,2};int[] b=a;b[0]=3;check("J05-002",a[0]+":"+b[0],"3:3"); }
        { int[][] a={{1},{2}};int[][] b=a.clone();b[0]=b[0].clone();b[0][0]=9;check("J05-003",a[0][0],1); }
        { Object[] a=new Object[2];a[0]=42;check("J05-004",a[0],42); }
        { Object o=new Integer[]{1};check("J05-005",o instanceof Object[],true); }
        { Object a=new int[2];check("J05-006",a.getClass(),int[].class); }
        { Object[] a=new int[2][0];check("J05-007",a.length,2); }
        { int[][] a=new int[2][3];check("J05-008",a[0].length,3); }
        { int[][] a={{1},{}};check("J05-009",a[0].length+":"+a[1].length,"1:0"); }
        { int[] a=new int[0];check("J05-010",a.length,0); }
        { int[] a={1};check("J05-011",a[0],1); }
        { int[] a={3,1,2};Arrays.sort(a);check("J05-012",Arrays.binarySearch(a,4),-4); }
        { int[] a={1,3,5};check("J05-013",Arrays.binarySearch(a,0),-1); }
        { String[] a={"x","y"};var l=Arrays.asList(a);check("J05-014",failure(()->l.add("z")),"UnsupportedOperationException"); }
        { var l=Arrays.asList(1,2,3); check("J05-015",l.size()+":"+l.get(0),"3:1"); }
        { List<? extends Number> n=new ArrayList<Integer>(List.of(3));check("J05-016",n.get(0),3); }
        { class Overloads {String f(List<String> x){return "S";} String f(Collection<Integer> x){return "I";}} var o=new Overloads();check("J05-017",o.f(List.of("a"))+o.f(List.of(1)),"SI"); }
        { var n=new ArrayList<Integer>();n.add(1);n.add(2);check("J05-018",n.get(0)+n.get(1),3); }
        { List<Integer> a=new ArrayList<>();a.add(7);check("J05-019",a.get(0),7); }
        { List<String> a=new ArrayList<>();List<Integer> b=new LinkedList<>();check("J05-020",a.getClass()==b.getClass(),false); }
        { List<?>[] a=new List<?>[2];a[0]=List.of("x");check("J05-021",a[0].get(0),"x"); }
        { List<?>[] a=new List<?>[2];a[0]=List.of(1,2);check("J05-022",a[0].size(),2); }
        { class Bounds {<T extends Comparable<T>> T f(T x){return x;}} check("J05-023",Arrays.stream(Bounds.class.getDeclaredMethods()).filter(m->m.getName().equals("f")).findFirst().orElseThrow().getReturnType(),Comparable.class); }
        { Object o=List.of(1);check("J05-024",o instanceof List<?>,true); }
        { List<String> a=new ArrayList<>();a.add("abc");check("J05-025",a.get(0).length(),3); }
        { List<String> a=new ArrayList<>();List raw=a;raw.add(7);Object x=a.get(0);check("J05-026",x,7); }
        { List<Number> n=List.of(1,2.5);check("J05-027",n.get(1).doubleValue(),2.5); }
        { class V { @SafeVarargs final int size(List<String>... a){return a[0].get(0).length();}} check("J05-028",new V().size(List.of("abc")),3); }
        { class Box<T>{T x;Box(T x){this.x=x;}} check("J05-029",new Box<>("v").x,"v"); }
        { var a=new ArrayList<>(List.of(1,2));captureSwap(a);check("J05-030",a.toString(),"[2, 1]"); }
        { var a=new ArrayList<>(List.of(1,2,3));captureSwap(a);check("J05-031",a.toString(),"[2, 1, 3]"); }
        { class Box<T>{T x;Box(T x){this.x=x;}} Box<Number> b=new Box<>(1);b.x=2.5;check("J05-032",b.x,2.5); }
        { class Factory {<T> T make(java.util.function.Supplier<T> s){return s.get();}} check("J05-033",new Factory().make(StringBuilder::new).length(),0); }
        { class Factory {<T> T[] make(java.util.function.IntFunction<T[]> f){return f.apply(2);}} check("J05-034",new Factory().make(String[]::new).getClass(),String[].class); }
        { class Overloads {String f(List<String> a){return "S";} String f(Set<Integer> a){return "I";}} check("J05-035",new Overloads().f(Set.of(1)),"I"); }
        { class A<T>{T f(T x){return x;}} class B extends A<String>{String f(String x){return x+x;}} A<String> a=new A<>();check("J05-036",a.f("a"),"a"); }
        { check("J05-037",compareNumbers(2,1),1); }
        { check("J05-038",compareNumbers(1,1),0); }
        { check("J05-039",R722TransferChecks.<Number>pair(1,2.5),"1:2.5"); }
        { Double x=identityNumber(2.5);check("J05-040",x,2.5); }
        { List<Integer> a=List.of(3);List<Object> b=new ArrayList<>();copyFirst(a,b);check("J05-041",b.get(0),3); }
        { List<? extends Number> a=new ArrayList<Integer>(List.of(1));Number n=a.get(0);check("J05-042",n,1); }
        { List<? extends Number> a=new ArrayList<Double>();a.add(null);check("J05-043",a.get(0),null); }
        { List<? super Integer> a=new ArrayList<Object>();a.add(1);check("J05-044",a.get(0),1); }
        { List<? super Integer> a=new ArrayList<Number>();a.add(2);check("J05-045",a.size(),1); }
        { List<? super Integer> a=new ArrayList<Number>();a.add(1);Object n=a.get(0);check("J05-046",n,1); }
        { List<Number> a=List.of(2.5);List<Object> b=new ArrayList<>();copyFirst(a,b);check("J05-047",b.get(0),2.5); }
        { List<?> a=new ArrayList<String>();a.add(null);check("J05-048",a.size(),1); }
        { List<?> a=new ArrayList<>(List.of("x"));check("J05-049",a.get(0)==null,false); }
        { List<?> a=new ArrayList<>(List.of(1,2));a.remove(0);check("J05-050",a.size(),1); }
        { List<?> a=new ArrayList<>(List.of(1,2));check("J05-051",a.remove(1),2); }
        { List<?> a=new ArrayList<>(List.of(1));a.set(0,null);check("J05-052",a.get(0),null); }
        { List<?> a=new ArrayList<>(List.of(1,2));captureSwap(a);check("J05-053",a.toString(),"[2, 1]"); }
        { List<Integer> a=new ArrayList<>();List<? super Integer> b=a;b.add(4);check("J05-054",a.get(0),4); }
        { check("J05-055",compareNumbers(3,2),1); }
        { List<Number> dst=new ArrayList<>();copyFirst(List.of(3),dst);check("J05-056",dst.toString(),"[3]"); }
        { List<Number> dst=new ArrayList<>();copyFirst(List.of(2.5),dst);check("J05-057",dst.get(0),2.5); }
        { var dst=new ArrayList<Number>(List.of(0,0,9));Collections.copy(dst,List.of(1,2));check("J05-058",dst.toString(),"[1, 2, 9]"); }
        { var dst=new ArrayList<Number>(10);check("J05-059",failure(()->Collections.copy(dst,List.of(1))),"IndexOutOfBoundsException"); }
        { List<? extends Number> a=new ArrayList<>(List.of(1));a.add(null);check("J05-060",a.size(),2); }
        { var a=new ArrayList<>(List.of(1,2,1));a.remove(Integer.valueOf(1));check("J05-061",a.toString(),"[2, 1]"); }
        { var a=new ArrayList<>(List.of(1,2,1));a.remove(1);check("J05-062",a.toString(),"[1, 1]"); }
        { var a=new ArrayList<>(List.of("a","b"));a.set(0,"c");check("J05-063",a.toString(),"[c, b]"); }
        { var a=Arrays.asList("a","b");a.set(1,"c");check("J05-064",a.toString(),"[a, c]"); }
        { var a=new ArrayList<>(List.of(1,2,3));var b=new ArrayList<>(a.subList(1,3));b.clear();check("J05-065",a.toString(),"[1, 2, 3]"); }
        { var a=new ArrayList<>(List.of(1));var b=Collections.unmodifiableList(a);check("J05-066",failure(()->b.add(2)),"UnsupportedOperationException"); }
        { var a=new ArrayList<>(List.of(1));var b=List.copyOf(a);a.set(0,9);check("J05-067",b.get(0),1); }
        { var a=Arrays.asList("a",null);check("J05-068",a.get(1),null); }
        { var a=Set.of(1,2);check("J05-069",a.size(),2); }
        { var a=new HashSet<>(List.of(1,1,2));a.add(3);check("J05-070",a.size(),3); }
        { var a=new LinkedHashSet<>(List.of(3,1,3,2));a.add(1);check("J05-071",a.toString(),"[3, 1, 2]"); }
        { var a=new TreeSet<Integer>(Comparator.reverseOrder());a.addAll(List.of(3,1,2));check("J05-072",a.toString(),"[3, 2, 1]"); }
        { var m=new HashMap<String,Integer>();check("J05-073",m.put("x",1),null); }
        { var m=new HashMap<String,Integer>();check("J05-074",m.getOrDefault("x",9),9); }
        { var m=new HashMap<String,Integer>();m.put("x",1);m.putIfAbsent("x",3);check("J05-075",m.get("x"),1); }
        { var m=new HashMap<String,Integer>();m.put("x",1);m.computeIfPresent("x",(k,v)->v+1);check("J05-076",m.get("x"),2); }
        { var m=Map.of("a",1,"b",2);check("J05-078",m.size(),2); }
        { var m=new HashMap<>(Map.of("a",1,"b",2));var keys=new HashSet<>(m.keySet());keys.remove("a");check("J05-079",m.size(),2); }
        { var q=new ArrayDeque<Integer>();check("J05-081",q.poll(),null); }
        { var q=new ArrayDeque<String>();q.addLast("A");q.addLast("B");check("J05-082",q.pop()+q.removeLast(),"AB"); }
        { var q=new LinkedList<String>();q.offer(null);check("J05-083",q.size(),1); }
        { var q=new PriorityQueue<Integer>(Comparator.reverseOrder());q.addAll(List.of(3,1,2));check("J05-084",q.poll()+":"+q.poll(),"3:2"); }
        { var a=new ArrayList<>(List.of(1,2));var it=a.iterator();check("J05-085",failure(it::remove),"IllegalStateException"); }
        { var a=new TreeMap<String,Integer>();a.put("a",1);a.put("A",2);check("J05-090",a.size()+":"+a.get("a"),"2:1"); }
        { var a=new ArrayList<>(Arrays.asList("b",null,"a"));a.sort(Comparator.nullsLast(Comparator.naturalOrder()));check("J05-091",a.toString(),"[a, b, null]"); }
        { var a=new ArrayList<>(List.of(1,2,3));var r=a.reversed();check("J05-094",r.getFirst()+":"+r.getLast(),"3:1"); }
        { var a=new ArrayList<>(List.of(7));check("J05-095",a.getFirst(),7); }
        { var m=new LinkedHashMap<String,Integer>();m.put("a",1);m.put("b",2);check("J05-099",m.reversed().lastEntry().getKey(),"a"); }
        for (int i=1;i<=100;i++) {
            String id=String.format(Locale.ROOT,"J05-%03d",i);
            if (!seen.contains(id)) throw new AssertionError("Missing check: "+id);
        }
        if (passed != 100 || seen.size() != 100) throw new AssertionError("Expected 100 distinct transfer checks, got "+passed);
        System.out.println("R7.23 total: "+passed);
    }
}
