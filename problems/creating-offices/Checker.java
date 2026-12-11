import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Creating Offices. Exit 0 = accepted. Validates that the
 *  number of offices equals the reference optimum and that every pair
 *  of offices is at distance at least d (via multi-source BFS Voronoi
 *  boundaries on the tree). */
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
        long d = in.nextLong();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        int[] eu = new int[Math.max(n - 1, 0)];
        int[] ev = new int[Math.max(n - 1, 0)];
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad edge in input");
            eu[i] = a;
            ev[i] = b;
            adj[a].add(b);
            adj[b].add(a);
        }

        long expectedK = ans.nextLong();
        long k = out.nextLong();
        if (k != expectedK) {
            throw new Reject("expected the maximum " + expectedK + " offices, got " + k);
        }
        int[] dist = new int[n + 1];
        int[] label = new int[n + 1];
        Arrays.fill(dist, -1);
        int[] queue = new int[Math.max(n, 1)];
        int qh = 0, qt = 0;
        boolean[] isOffice = new boolean[n + 1];
        for (long i = 0; i < k; i++) {
            long x = out.nextLong();
            if (x < 1 || x > n) throw new Reject("office city " + x + " out of range");
            if (isOffice[(int) x]) throw new Reject("duplicate office city " + x);
            isOffice[(int) x] = true;
            dist[(int) x] = 0;
            label[(int) x] = (int) x;
            queue[qt++] = (int) x;
        }
        out.expectEnd();

        while (qh < qt) {
            int u = queue[qh++];
            for (int v : adj[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    label[v] = label[u];
                    queue[qt++] = v;
                }
            }
        }
        if (k > 0) {
            for (int i = 0; i < n - 1; i++) {
                int a = eu[i], b = ev[i];
                if (label[a] != label[b] && (long) dist[a] + 1 + dist[b] < d) {
                    throw new Reject("offices " + label[a] + " and " + label[b] + " are closer than " + d);
                }
            }
        }
    }
}
