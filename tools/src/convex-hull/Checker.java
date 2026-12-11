import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Convex Hull. Exit 0 = accepted. The set of hull points (any
 *  order) is unique, so it is compared against the reference answer set. */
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

    static long pack(long x, long y) {
        return ((x & 0xffffffffL) << 32) | (y & 0xffffffffL);
    }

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
        for (int i = 0; i < n; i++) {
            in.nextLong();
            in.nextLong();
        }

        long expectedCount = ans.nextLong();
        Set<Long> expected = new HashSet<>();
        for (long i = 0; i < expectedCount; i++) {
            long x = ans.nextLong(), y = ans.nextLong();
            expected.add(pack(x, y));
        }

        long k = out.nextLong();
        if (k != expectedCount) {
            throw new Reject("expected " + expectedCount + " hull points, got " + k);
        }
        Set<Long> got = new HashSet<>();
        for (long i = 0; i < k; i++) {
            long x = out.nextLong(), y = out.nextLong();
            if (!got.add(pack(x, y))) throw new Reject("duplicate hull point " + x + " " + y);
        }
        out.expectEnd();
        if (!got.equals(expected)) throw new Reject("hull point set differs from the correct set");
    }
}
