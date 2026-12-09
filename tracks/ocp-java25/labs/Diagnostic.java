import java.util.Optional;
import java.util.stream.Stream;

public class Diagnostic {
    public static void main(String[] args) {
        var x = 7 / 2;
        System.out.println(x);
        String a = "ab";
        String b = new String("ab");
        System.out.println(a == b);
        System.out.println(a.equals(b));
        System.out.println(Stream.of(1,2,3,4).filter(n -> n % 2 == 0).mapToInt(n -> n).sum());
        System.out.println(Optional.of("a").orElseThrow());
        int n = switch ("A") { case "A" -> 1; default -> 0; };
        System.out.println(n);
    }
}
