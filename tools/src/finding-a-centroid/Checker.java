import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Finding a Centroid. Exit 0 = accepted. */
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
        int n = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt(), b = in.nextInt();
            if (a < 1 || a > n || b < 1 || b > n) throw new Reject("edge endpoint out of range in input");
            adj[a].add(b);
            adj[b].add(a);
        }

        long picked = out.nextLong();
        out.expectEnd();
        if (picked < 1 || picked > n) throw new Reject("centroid " + picked + " out of range");
        int c = (int) picked;

        // Every component left after removing c must have at most n / 2 nodes.
        boolean[] seen = new boolean[n + 1];
        seen[c] = true;
        int[] stack = new int[Math.max(n, 1)];
        for (int start : adj[c]) {
            if (seen[start]) continue;
            int component = 0;
            int sp = 0;
            stack[sp++] = start;
            seen[start] = true;
            while (sp > 0) {
                int u = stack[--sp];
                component++;
                for (int v : adj[u]) {
                    if (!seen[v]) {
                        seen[v] = true;
                        stack[sp++] = v;
                    }
                }
            }
            if (component > n / 2) {
                throw new Reject("component of size " + component + " remains after removing " + c);
            }
        }
    }
}
