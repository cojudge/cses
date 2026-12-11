import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Flight Routes Check. Exit 0 = accepted. */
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
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = in.nextInt(); eb[i] = in.nextInt(); start[ea[i] + 1]++; }
        String expected = ans.next(), got = out.next();
        if (!got.equals("YES") && !got.equals("NO")) throw new Reject("expected YES or NO, got '" + abbrev(got) + "'");
        if (!got.equals(expected)) throw new Reject("answer should be " + expected);
        if (got.equals("YES")) { out.expectEnd(); return; }
        long a = out.nextLong(), b = out.nextLong();
        out.expectEnd();
        if (a < 1 || a > n || b < 1 || b > n) throw new Reject("city out of range");
        if (a == b) throw new Reject("a city can always reach itself");
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        boolean[] seen = new boolean[n + 1];
        int[] st = new int[n + 1];
        int top = 0;
        st[top++] = (int) a;
        seen[(int) a] = true;
        while (top > 0) {
            int v = st[--top];
            for (int j = start[v]; j < start[v + 1]; j++) if (!seen[adj[j]]) { seen[adj[j]] = true; st[top++] = adj[j]; }
        }
        if (seen[(int) b]) throw new Reject("city " + b + " can be reached from city " + a);
    }
}
