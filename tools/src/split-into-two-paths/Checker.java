import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Split into Two Paths. Exit 0 = accepted. Validates a YES
 *  answer (two directed paths partitioning the vertex set) or a NO
 *  answer (cross-checked against the reference classification). */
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
        String peek() { return hasNext() ? t[i] : null; }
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
        Set<Long> edges = new HashSet<>();
        for (int i = 0; i < m; i++) {
            long a = in.nextLong(), b = in.nextLong();
            if (a < 1 || a > n || b < 1 || b > n) throw new Reject("bad edge in input");
            edges.add((a << 32) | (b & 0xffffffffL));
        }

        String verdict = out.next();
        if ("NO".equals(verdict)) {
            out.expectEnd();
            if (!ans.hasNext() || !"NO".equals(ans.next())) {
                throw new Reject("claimed NO but two paths exist");
            }
            return;
        }
        if (!"YES".equals(verdict)) throw new Reject("expected YES or NO, got '" + abbrev(verdict) + "'");

        boolean[] used = new boolean[n + 1];
        for (int pi = 0; pi < 2; pi++) {
            long len = out.nextLong();
            if (len < 0 || len > n) throw new Reject("bad path length " + len);
            long prev = -1;
            for (long j = 0; j < len; j++) {
                long v = out.nextLong();
                if (v < 1 || v > n) throw new Reject("node " + v + " out of range");
                if (used[(int) v]) throw new Reject("node " + v + " appears in both paths (or twice)");
                used[(int) v] = true;
                if (prev != -1 && !edges.contains((prev << 32) | (v & 0xffffffffL))) {
                    throw new Reject("no edge " + prev + " -> " + v + " in the graph");
                }
                prev = v;
            }
        }
        out.expectEnd();
        for (int v = 1; v <= n; v++) {
            if (!used[v]) throw new Reject("node " + v + " is missing from the paths");
        }
    }
}
