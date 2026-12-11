import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: System of Linear Equations. Exit 0 = accepted. */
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

    static final long P = 1_000_000_007L;

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt(), m = in.nextInt();
        long[][] a = new long[n][m + 1];
        for (int i = 0; i < n; i++) for (int j = 0; j <= m; j++) a[i][j] = in.nextLong();
        String expected = ans.next(), got = out.next();
        boolean expNo = expected.equals("-1"), gotNo = got.equals("-1");
        if (expNo || gotNo) {
            if (expNo != gotNo) throw new Reject(expNo ? "the system has no solution" : "the system has a solution");
            if (expNo) { out.expectEnd(); return; }
        }
        long[] x = new long[m];
        for (int j = 0; j < m; j++) {
            String s = j == 0 ? got : out.next();
            long v;
            try { v = Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
            if (v < 0 || v >= P) throw new Reject("x" + (j + 1) + " = " + v + " is outside [0, 10^9+7)");
            x[j] = v;
        }
        out.expectEnd();
        for (int i = 0; i < n; i++) {
            long s = 0;
            for (int j = 0; j < m; j++) s = (s + a[i][j] * x[j]) % P;
            if (s != a[i][m]) throw new Reject("equation " + (i + 1) + " is not satisfied");
        }
    }
}
