import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Network Renovation. Exit 0 = accepted. Validates the count
 *  is the optimum ceil(leaves / 2) and every original tree edge is
 *  covered by at least one added connection's tree path (equivalently,
 *  the augmented network is bridgeless). */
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

    static final int LOG = 19;
    static int[][] up;
    static int[] depth;

    static int lca(int u, int v) {
        if (depth[u] < depth[v]) {
            int t = u;
            u = v;
            v = t;
        }
        int diff = depth[u] - depth[v];
        for (int j = 0; j < LOG; j++) {
            if (((diff >> j) & 1) == 1) u = up[j][u];
        }
        if (u == v) return u;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[j][u] != up[j][v]) {
                u = up[j][u];
                v = up[j][v];
            }
        }
        return up[0][u];
    }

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
            long a = in.nextLong(), b = in.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad edge in input");
            adj[(int) a].add((int) b);
            adj[(int) b].add((int) a);
        }
        int leaves = 0;
        for (int i = 1; i <= n; i++) {
            if (adj[i].size() == 1) leaves++;
        }
        if (n == 1) leaves = 1;
        long expectedK = (leaves + 1L) / 2;
        long k = out.nextLong();
        if (k != expectedK) {
            throw new Reject("expected the minimum " + expectedK + " new connections, got " + k);
        }

        // Root the tree at 1 (iterative) and prepare LCA tables.
        int[] parent = new int[n + 1];
        depth = new int[n + 1];
        up = new int[LOG][n + 1];
        int[] order = new int[Math.max(n, 1)];
        int ordCnt = 0;
        int[] stack = new int[Math.max(n, 1)];
        int sp = 0;
        parent[1] = 1;
        depth[1] = 0;
        up[0][1] = 1;
        stack[sp++] = 1;
        boolean[] seen = new boolean[n + 1];
        seen[1] = true;
        while (sp > 0) {
            int u = stack[--sp];
            order[ordCnt++] = u;
            for (int v : adj[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    parent[v] = u;
                    depth[v] = depth[u] + 1;
                    up[0][v] = u;
                    stack[sp++] = v;
                }
            }
        }
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) up[j][v] = up[j - 1][ up[j - 1][v] ];
        }

        // Difference counters: diff[x]++ and diff[y]++ and diff[lca] -= 2
        // per added connection; subtree sums then count, for each tree
        // edge, how many added paths cover it.
        int[] diff = new int[n + 1];
        for (long i = 0; i < k; i++) {
            long a = out.nextLong(), b = out.nextLong();
            if (a < 1 || a > n || b < 1 || b > n || a == b) throw new Reject("bad new connection " + a + " " + b);
            int w = lca((int) a, (int) b);
            diff[(int) a]++;
            diff[(int) b]++;
            diff[w] -= 2;
        }
        out.expectEnd();

        for (int idx = ordCnt - 1; idx >= 0; idx--) {
            int u = order[idx];
            if (u != 1) {
                if (diff[u] == 0) {
                    throw new Reject("tree edge " + parent[u] + "-" + u + " is not covered by any new connection");
                }
                diff[parent[u]] += diff[u];
            }
        }
    }
}
