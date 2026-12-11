import java.io.*;
import java.util.*;

/** Reference solution: Tree Coin Collecting I (CSES 3114). Nearest-coin tables + chain minima. */
public class Main {
    static final int LOG = 19;
    static final int INF = 1000000000;
    static int[][] up, mn;
    static int[] depth, parent, down, upDist, Hval;

    static int lca(int a, int b) {
        if (depth[a] < depth[b]) {
            int t = a;
            a = b;
            b = t;
        }
        int diff = depth[a] - depth[b];
        for (int j = 0; j < LOG; j++) {
            if (((diff >> j) & 1) == 1) a = up[j][a];
        }
        if (a == b) return a;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[j][a] != up[j][b]) {
                a = up[j][a];
                b = up[j][b];
            }
        }
        return up[0][a];
    }

    static int jumpUp(int v, int steps) {
        for (int j = 0; j < LOG; j++) {
            if (((steps >> j) & 1) == 1) v = up[j][v];
        }
        return v;
    }

    static int chainMin(int v, int steps) {
        int res = INF;
        int cur = v;
        int bit = 0;
        while (steps > 0) {
            if ((steps & 1) == 1) {
                res = Math.min(res, mn[bit][cur]);
                cur = up[bit][cur];
            }
            steps >>= 1;
            bit++;
        }
        return res;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        int[] coin = new int[n + 1];
        for (int i = 1; i <= n; i++) coin[i] = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }

        parent = new int[n + 1];
        depth = new int[n + 1];
        int[] order = new int[n];
        int ordCnt = 0;
        int[] stack = new int[Math.max(n, 1)];
        int sp = 0;
        parent[1] = -1;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            order[ordCnt++] = u;
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    depth[v] = depth[u] + 1;
                    stack[sp++] = v;
                }
            }
        }
        up = new int[LOG][n + 1];
        for (int v = 1; v <= n; v++) up[0][v] = parent[v] > 0 ? parent[v] : v;
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) up[j][v] = up[j - 1][ up[j - 1][v] ];
        }

        down = new int[n + 1];
        upDist = new int[n + 1];
        Arrays.fill(down, INF);
        Arrays.fill(upDist, INF);
        for (int oi = n - 1; oi >= 0; oi--) {
            int u = order[oi];
            if (coin[u] == 1) down[u] = 0;
            for (int v : adj[u]) {
                if (v != parent[u]) down[u] = Math.min(down[u], down[v] + 1);
            }
        }
        for (int oi = 0; oi < n; oi++) {
            int u = order[oi];
            for (int v : adj[u]) {
                if (v == parent[u]) continue;
                int best = upDist[u];
                for (int w : adj[u]) {
                    if (w != parent[u] && w != v) best = Math.min(best, down[w] + 1);
                }
                if (coin[u] == 1) best = Math.min(best, 0);
                upDist[v] = best >= INF ? INF : best + 1;
            }
        }

        // H[v]: best detour distance from parent[v] excluding subtree v.
        Hval = new int[n + 1];
        Arrays.fill(Hval, INF);
        for (int v = 1; v <= n; v++) {
            int p = parent[v];
            if (p <= 0) continue;
            int best = coin[p] == 1 ? 0 : INF;
            for (int w : adj[p]) {
                if (parent[w] == p && w != v) best = Math.min(best, down[w] + 1);
            }
            Hval[v] = best;
        }
        mn = new int[LOG][n + 1];
        for (int v = 1; v <= n; v++) mn[0][v] = Hval[v];
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                mn[j][v] = Math.min(mn[j - 1][v], mn[j - 1][ up[j - 1][v] ]);
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            int w = lca(a, b);
            int base = depth[a] + depth[b] - 2 * depth[w];
            int da = depth[a] - depth[w];
            int db = depth[b] - depth[w];
            int childA = da >= 1 ? jumpUp(a, da - 1) : -1;
            int childB = db >= 1 ? jumpUp(b, db - 1) : -1;
            int detour = upDist[w];
            if (coin[w] == 1) detour = Math.min(detour, 0);
            for (int nb : adj[w]) {
                if (parent[nb] == w && nb != childA && nb != childB) {
                    detour = Math.min(detour, down[nb] + 1);
                }
            }
            if (da >= 1) {
                detour = Math.min(detour, down[a]);
                detour = Math.min(detour, chainMin(a, da));
            }
            if (db >= 1) {
                detour = Math.min(detour, down[b]);
                detour = Math.min(detour, chainMin(b, db));
            }
            sb.append(base + 2 * detour).append('\n');
        }
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
