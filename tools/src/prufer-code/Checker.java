import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Prüfer Code. Exit 0 = accepted. The edge set of the tree is
 *  unique, so it is compared order-free against the reference answer. */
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

    static long pack(long a, long b) {
        long lo = Math.min(a, b), hi = Math.max(a, b);
        return (lo << 32) | (hi & 0xffffffffL);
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
        for (int i = 0; i < n - 2; i++) {
            long c = in.nextLong();
            if (c < 1 || c > n) throw new Reject("code value out of range in input");
        }

        Set<Long> expected = new HashSet<>();
        for (int i = 0; i < n - 1; i++) {
            long a = ans.nextLong(), b = ans.nextLong();
            expected.add(pack(a, b));
        }

        Set<Long> got = new HashSet<>();
        for (int i = 0; i < n - 1; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad edge " + a + " " + b + " in output");
            if (!got.add(pack(a, b))) throw new Reject("duplicate edge " + a + " " + b + " in output");
        }
        out.expectEnd();
        if (!got.equals(expected)) throw new Reject("edge set differs from the correct tree");
    }
}
