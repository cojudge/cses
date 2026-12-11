import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Raab Game I. Exit 0 = accepted. */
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
        int t = in.nextInt();
        for (int tc = 1; tc <= t; tc++) {
            int n = in.nextInt(), a = in.nextInt(), b = in.nextInt();
            String expected = ans.next();
            if (expected.equals("YES")) { for (int i = 0; i < 2 * n; i++) ans.next(); }
            String got = out.next();
            if (!got.equals("YES") && !got.equals("NO")) throw new Reject("test " + tc + ": expected YES or NO, got '" + abbrev(got) + "'");
            if (!got.equals(expected)) throw new Reject("test " + tc + " (n=" + n + ", a=" + a + ", b=" + b + "): answer should be " + expected);
            if (got.equals("NO")) continue;
            int[][] cards = new int[2][n];
            for (int p = 0; p < 2; p++) {
                boolean[] seen = new boolean[n + 1];
                for (int i = 0; i < n; i++) {
                    long v = out.nextLong();
                    if (v < 1 || v > n) throw new Reject("test " + tc + ": card " + v + " is outside 1.." + n);
                    if (seen[(int) v]) throw new Reject("test " + tc + ": player " + (p + 1) + " plays card " + v + " twice");
                    seen[(int) v] = true;
                    cards[p][i] = (int) v;
                }
            }
            int sa = 0, sb = 0;
            for (int i = 0; i < n; i++) {
                if (cards[0][i] > cards[1][i]) sa++;
                else if (cards[1][i] > cards[0][i]) sb++;
            }
            if (sa != a || sb != b) throw new Reject("test " + tc + ": the game ends " + sa + "-" + sb + ", expected " + a + "-" + b);
        }
        out.expectEnd();
    }
}
