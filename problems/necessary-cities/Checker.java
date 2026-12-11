import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Necessary Cities. Exit 0 = accepted. The set of articulation
 *  points is unique, so it is compared order-free against the reference. */
public class Main {
    static final class Tokens {
        private final String[] t;
        private int i = 0;
        Tokens(String file) throws IOException {
            String s = new String(Files.readAllBytes(Paths.get(file)));
            String trimmed = s.trim();
            t = trimmed.isEmpty() ? new String[0] : trimmed.split("\\s+");
        }
        boolean hasNext() { return i < t.length; }
        String next() {
            if (i >= t.length) throw new Reject("output ended too early");
            return t[i++];
        }
        long nextLong() {
            String s = next();
            try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
        }
        int nextInt() { return (int) nextLong(); }
        void expectEnd() { if (hasNext()) throw new Reject("extra output after the answer: '" + abbrev(t[i]) + "'"); }
    }

    static final class Reject extends RuntimeException {
        Reject(String m) { super(m); }
    }

    static String abbrev(String s) { return s.length() > 40 ? s.substring(0, 40) + "..." : s; }

    public static void main(String[] args) throws IOException {
        Tokens in = new Tokens("input.txt"), out = new Tokens("output.txt"), ans = new Tokens("answer.txt");
        try {
            check(in, out, ans);
        } catch (Reject r) {
            System.out.println("Wrong answer: " + r.getMessage());
            System.exit(1);
        }
        System.out.println("ok");
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int m = in.nextInt();
        for (int i = 0; i < m; i++) {
            long a = in.nextLong(), b = in.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad road in input");
        }

        long expectedCount = ans.nextLong();
        Set<Long> expected = new HashSet<>();
        for (long i = 0; i < expectedCount; i++) {
            expected.add(ans.nextLong());
        }

        long k = out.nextLong();
        if (k != expectedCount) {
            throw new Reject("expected " + expectedCount + " necessary cities, got " + k);
        }
        Set<Long> got = new HashSet<>();
        for (long i = 0; i < k; i++) {
            long c = out.nextLong();
            if (c < 1 || c > n) throw new Reject("city " + c + " out of range");
            if (!got.add(c)) throw new Reject("duplicate city " + c + " in output");
        }
        out.expectEnd();
        if (!got.equals(expected)) throw new Reject("set of necessary cities differs from the correct set");
    }
}
