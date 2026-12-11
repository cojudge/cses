import java.io.*;
import java.util.*;

/** Reference solution: Counting Paths (CSES 1136). Difference counts + LCA. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt(), b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }

        int LOG = 1;
        while ((1 << LOG) <= n) LOG++;
        int[][] up = new int[n + 1][LOG];
        int[] depth = new int[n + 1];
        int[] parent = new int[n + 1];
        int[] order = new int[n];

        // Iterative walk from node 1 (no recursion on a chain-shaped tree).
        int[] stack = new int[n];
        int sp = 0, ord = 0;
        parent[1] = -1;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            order[ord++] = u;
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    depth[v] = depth[u] + 1;
                    up[v][0] = u;
                    stack[sp++] = v;
                }
            }
        }
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                int mid = up[v][j - 1];
                up[v][j] = mid == 0 ? 0 : up[mid][j - 1];
            }
        }

        // Difference counts: +1 at both endpoints, -1 at the LCA and -1 at
        // the LCA's parent. Subtree sums then count paths through each node.
        int[] diff = new int[n + 1];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt(), b = in.nextInt();
            int w = lca(up, depth, LOG, a, b);
            diff[a]++;
            diff[b]++;
            diff[w]--;
            if (parent[w] > 0) diff[parent[w]]--;
        }
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            if (parent[u] > 0) diff[parent[u]] += diff[u];
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            if (i > 1) sb.append(' ');
            sb.append(diff[i]);
        }
        sb.append('\n');
        System.out.print(sb);
    }

    static int lca(int[][] up, int[] depth, int LOG, int a, int b) {
        if (depth[a] < depth[b]) { int t = a; a = b; b = t; }
        int diff = depth[a] - depth[b];
        for (int j = LOG - 1; j >= 0; j--) {
            if ((diff & (1 << j)) != 0) a = up[a][j];
        }
        if (a == b) return a;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[a][j] != up[b][j]) {
                a = up[a][j];
                b = up[b][j];
            }
        }
        return up[a][0];
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            int val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
