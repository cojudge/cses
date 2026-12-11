import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Message Route. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt();
        HashSet<Long> edges = new HashSet<>();
        for (int i = 0; i < m; i++) {
            long a = in.nextInt(), b = in.nextInt();
            edges.add(a * 200003L + b);
            edges.add(b * 200003L + a);
        }
        String expected = ans.next(), got = out.next();
        if (expected.equals("IMPOSSIBLE") || got.equals("IMPOSSIBLE")) {
            if (!got.equals(expected)) throw new Reject("expected " + (expected.equals("IMPOSSIBLE") ? "IMPOSSIBLE" : "a route"));
            out.expectEnd();
            return;
        }
        long k;
        try { k = Long.parseLong(got); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(got) + "'"); }
        long best = Long.parseLong(expected);
        if (k != best) throw new Reject("route has " + k + " computers, the minimum is " + best);
        long prev = -1;
        for (long i = 0; i < k; i++) {
            long v = out.nextLong();
            if (v < 1 || v > n) throw new Reject("computer " + v + " out of range");
            if (i == 0 && v != 1) throw new Reject("route must start at 1");
            if (i == k - 1 && v != n) throw new Reject("route must end at " + n);
            if (i > 0 && !edges.contains(prev * 200003L + v)) throw new Reject("no connection between " + prev + " and " + v);
            prev = v;
        }
        out.expectEnd();
    }
}
