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
            int n = in.nextInt(), m = in.nextInt();
            int y = in.nextInt(), x = in.nextInt(), y2 = in.nextInt(), x2 = in.nextInt();
            String expected = ans.next();
            if (expected.equals("YES")) ans.next();
            String got = out.next();
            if (!got.equals("YES") && !got.equals("NO")) throw new Reject("test " + tc + ": expected YES or NO, got '" + abbrev(got) + "'");
            if (!got.equals(expected)) throw new Reject("test " + tc + ": answer should be " + expected);
            if (got.equals("NO")) continue;
            String path = out.next();
            if (path.length() != n * m - 1) throw new Reject("test " + tc + ": path has " + path.length() + " moves, expected " + (n * m - 1));
            boolean[][] seen = new boolean[n + 1][m + 1];
            seen[y][x] = true;
            for (int i = 0; i < path.length(); i++) {
                char c = path.charAt(i);
                if (c == 'U') y--; else if (c == 'D') y++; else if (c == 'L') x--; else if (c == 'R') x++;
                else throw new Reject("test " + tc + ": invalid move character '" + c + "'");
                if (y < 1 || y > n || x < 1 || x > m) throw new Reject("test " + tc + ": path leaves the grid at move " + (i + 1));
                if (seen[y][x]) throw new Reject("test " + tc + ": square (" + y + "," + x + ") visited twice");
                seen[y][x] = true;
            }
            if (y != y2 || x != x2) throw new Reject("test " + tc + ": path ends at (" + y + "," + x + ") instead of (" + y2 + "," + x2 + ")");
        }
        out.expectEnd();
    }
}
