import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Graph Coloring. Exit 0 = accepted. */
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
        int[] ea = new int[m], eb = new int[m];
        for (int i = 0; i < m; i++) { ea[i] = in.nextInt(); eb[i] = in.nextInt(); }
        long best = ans.nextLong(), k = out.nextLong();
        if (k != best) throw new Reject("the minimum number of colours is " + best + ", not " + k);
        long[] color = new long[n + 1];
        for (int v = 1; v <= n; v++) {
            color[v] = out.nextLong();
            if (color[v] < 1 || color[v] > k) throw new Reject("colour of node " + v + " is outside 1.." + k);
        }
        out.expectEnd();
        for (int i = 0; i < m; i++)
            if (color[ea[i]] == color[eb[i]]) throw new Reject("nodes " + ea[i] + " and " + eb[i] + " are adjacent but share colour " + color[ea[i]]);
    }
}
