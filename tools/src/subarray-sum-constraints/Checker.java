import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Subarray Sum Constraints. Exit 0 = accepted. Validates any
 *  YES array against all constraints and bounds; a NO verdict is
 *  cross-checked against the reference classification. */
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
        int[] L = new int[m];
        int[] R = new int[m];
        long[] S = new long[m];
        for (int i = 0; i < m; i++) {
            L[i] = in.nextInt();
            R[i] = in.nextInt();
            S[i] = in.nextLong();
        }

        String verdict = out.next();
        if ("NO".equals(verdict)) {
            out.expectEnd();
            if (!ans.hasNext() || !"NO".equals(ans.next())) {
                throw new Reject("claimed NO but a solution exists");
            }
            return;
        }
        if (!"YES".equals(verdict)) throw new Reject("expected YES or NO, got '" + abbrev(verdict) + "'");

        long[] pref = new long[n + 1];
        for (int i = 1; i <= n; i++) {
            long v = out.nextLong();
            if (v < -1000000000000000L || v > 1000000000000000L) {
                throw new Reject("x[" + i + "] out of bounds");
            }
            pref[i] = pref[i - 1] + v;
        }
        out.expectEnd();
        for (int i = 0; i < m; i++) {
            if (pref[R[i]] - pref[L[i] - 1] != S[i]) {
                throw new Reject("constraint " + (i + 1) + " violated");
            }
        }
    }
}
