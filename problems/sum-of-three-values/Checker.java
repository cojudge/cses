import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Sum of Three Values. Exit 0 = accepted. */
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
        long x = in.nextLong();
        long[] a = new long[n + 1];
        for (int i = 1; i <= n; i++) a[i] = in.nextLong();
        String expected = ans.next(), got = out.next();
        if (expected.equals("IMPOSSIBLE")) {
            if (!got.equals("IMPOSSIBLE")) throw new Reject("no valid answer exists, expected IMPOSSIBLE");
            out.expectEnd();
            return;
        }
        if (got.equals("IMPOSSIBLE")) throw new Reject("a valid answer exists, but IMPOSSIBLE was printed");
        final int K = 3;
        long[] p = new long[K];
        try { p[0] = Long.parseLong(got); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(got) + "'"); }
        for (int i = 1; i < K; i++) p[i] = out.nextLong();
        out.expectEnd();
        long sum = 0;
        for (int i = 0; i < K; i++) {
            if (p[i] < 1 || p[i] > n) throw new Reject("position " + p[i] + " is outside 1.." + n);
            for (int j = 0; j < i; j++) if (p[i] == p[j]) throw new Reject("positions must be distinct");
            sum += a[(int) p[i]];
        }
        if (sum != x) throw new Reject("values at the given positions sum to " + sum + ", not " + x);
    }
}
