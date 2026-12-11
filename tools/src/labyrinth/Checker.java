import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Labyrinth. Exit 0 = accepted. */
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
        String[] g = new String[n];
        for (int i = 0; i < n; i++) g[i] = in.next();
        String expected = ans.next(), got = out.next();
        if (!got.equals("YES") && !got.equals("NO")) throw new Reject("expected YES or NO, got '" + abbrev(got) + "'");
        if (!got.equals(expected)) throw new Reject("answer should be " + expected);
        if (got.equals("NO")) { out.expectEnd(); return; }
        long best = ans.nextLong();
        long len = out.nextLong();
        if (len != best) throw new Reject("path length " + len + " is not the shortest (" + best + ")");
        String path = len == 0 ? "" : out.next();
        out.expectEnd();
        if (path.length() != len) throw new Reject("path string has length " + path.length() + ", expected " + len);
        int r = -1, c = -1;
        for (int i = 0; i < n; i++) { int j = g[i].indexOf('A'); if (j >= 0) { r = i; c = j; } }
        for (int k = 0; k < path.length(); k++) {
            char ch = path.charAt(k);
            if (ch == 'U') r--; else if (ch == 'D') r++; else if (ch == 'L') c--; else if (ch == 'R') c++;
            else throw new Reject("invalid move character '" + ch + "'");
            if (r < 0 || r >= n || c < 0 || c >= m) throw new Reject("step " + (k + 1) + " leaves the grid");
            if (g[r].charAt(c) == '#') throw new Reject("step " + (k + 1) + " walks into a wall");
        }
        if (g[r].charAt(c) != 'B') throw new Reject("path does not end at B");
    }
}
