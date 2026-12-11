import java.io.*;
import java.nio.file.*;
import java.util.*;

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
        String peek() { return i < t.length ? t[i] : ""; }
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

    /** Reads n values and checks they form a permutation of 1..n. */
    static int[] readPermutation(Tokens out, int n, String what) {
        int[] p = new int[n];
        boolean[] seen = new boolean[n + 1];
        for (int i = 0; i < n; i++) {
            long v = out.nextLong();
            if (v < 1 || v > n) throw new Reject(what + ": value " + v + " is outside 1.." + n);
            if (seen[(int) v]) throw new Reject(what + ": value " + v + " appears twice");
            seen[(int) v] = true;
            p[i] = (int) v;
        }
        return p;
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        boolean expectImpossible = ans.peek().equals("IMPOSSIBLE");
        if (out.peek().equals("IMPOSSIBLE")) {
            out.next();
            out.expectEnd();
            if (!expectImpossible) throw new Reject("a grid exists but IMPOSSIBLE was printed");
            return;
        }
        if (expectImpossible) throw new Reject("expected IMPOSSIBLE");
        long[] row = new long[n], col = new long[n];
        int[] count = new int[n + 1];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) {
                long v = out.nextLong();
                if (v < 1 || v > n) throw new Reject("value " + v + " at row " + (i + 1) + " is outside 1.." + n);
                count[(int) v]++;
                row[i] += v;
                col[j] += v;
            }
        out.expectEnd();
        for (int v = 1; v <= n; v++)
            if (count[v] != n) throw new Reject("value " + v + " occurs " + count[v] + " times, expected " + n);
        HashSet<Long> sums = new HashSet<>();
        for (int i = 0; i < n; i++) { sums.add(row[i]); sums.add(col[i]); }
        if (sums.size() != 2 * n) throw new Reject("only " + sums.size() + " distinct row/column sums, expected " + 2 * n);
    }
}
