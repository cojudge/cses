import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Monsters. Exit 0 = accepted. */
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
        int n = in.nextInt(), m = in.nextInt(), total = n * m;
        char[] g = new char[total];
        for (int i = 0; i < n; i++) {
            String row = in.next();
            if (row.length() != m) throw new Reject("bad input row");
            for (int j = 0; j < m; j++) g[i * m + j] = row.charAt(j);
        }
        String expected = ans.next(), got = out.next();
        if (!got.equals("YES") && !got.equals("NO")) throw new Reject("expected YES or NO, got '" + abbrev(got) + "'");
        if (!got.equals(expected)) throw new Reject("answer should be " + expected);
        if (got.equals("NO")) { out.expectEnd(); return; }
        long len = out.nextLong();
        if (len < 0 || len > (long) total) throw new Reject("route length " + len + " is outside 0.." + total);
        String path = len == 0 ? "" : out.next();
        out.expectEnd();
        if (path.length() != len) throw new Reject("route string has length " + path.length() + ", expected " + len);
        int[] md = new int[total];
        Arrays.fill(md, Integer.MAX_VALUE);
        int[] q = new int[total];
        int head = 0, tail = 0, cur = -1;
        for (int i = 0; i < total; i++) {
            if (g[i] == 'M') { md[i] = 0; q[tail++] = i; }
            if (g[i] == 'A') cur = i;
        }
        while (head < tail) {
            int c = q[head++], r = c / m, col = c % m;
            int[] nb = {r > 0 ? c - m : -1, r < n - 1 ? c + m : -1, col > 0 ? c - 1 : -1, col < m - 1 ? c + 1 : -1};
            for (int x : nb) if (x >= 0 && g[x] != '#' && md[x] == Integer.MAX_VALUE) { md[x] = md[c] + 1; q[tail++] = x; }
        }
        int r = cur / m, c = cur % m;
        for (int k = 0; k < len; k++) {
            char ch = path.charAt(k);
            if (ch == 'U') r--; else if (ch == 'D') r++; else if (ch == 'L') c--; else if (ch == 'R') c++;
            else throw new Reject("invalid move character '" + ch + "'");
            if (r < 0 || r >= n || c < 0 || c >= m) throw new Reject("step " + (k + 1) + " leaves the grid");
            if (g[r * m + c] == '#') throw new Reject("step " + (k + 1) + " walks into a wall");
            if (k + 1 >= md[r * m + c]) throw new Reject("a monster can catch you at step " + (k + 1));
        }
        if (!(r == 0 || r == n - 1 || c == 0 || c == m - 1)) throw new Reject("route does not end on the border");
    }
}
