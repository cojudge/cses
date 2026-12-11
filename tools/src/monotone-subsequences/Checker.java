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
        int t = in.nextInt();
        for (int tc = 1; tc <= t; tc++) {
            int n = in.nextInt(), k = in.nextInt();
            boolean expectImpossible = ans.peek().equals("IMPOSSIBLE");
            if (expectImpossible) ans.next(); else for (int i = 0; i < n; i++) ans.next();
            if (out.peek().equals("IMPOSSIBLE")) {
                out.next();
                if (!expectImpossible) throw new Reject("test " + tc + ": a permutation exists but IMPOSSIBLE was printed");
                continue;
            }
            if (expectImpossible) throw new Reject("test " + tc + ": expected IMPOSSIBLE");
            int[] p = readPermutation(out, n, "test " + tc);
            int[] inc = new int[n], dec = new int[n];
            int best = 0;
            for (int i = 0; i < n; i++) {
                inc[i] = dec[i] = 1;
                for (int j = 0; j < i; j++) {
                    if (p[j] < p[i]) inc[i] = Math.max(inc[i], inc[j] + 1);
                    else dec[i] = Math.max(dec[i], dec[j] + 1);
                }
                best = Math.max(best, Math.max(inc[i], dec[i]));
            }
            if (best != k) throw new Reject("test " + tc + ": longest monotone subsequence has " + best + " elements, expected " + k);
        }
        out.expectEnd();
    }
}
