import java.io.*;
import java.util.*;

/** Reference solution: MST Edge Check (CSES 3407). Kruskal + binary lifting path maximum. */
public class Main {
    static int find(int[] parent, int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }

    static final class MstEdge {
        final int to;
        final int w;

        MstEdge(int to, int w) {
            this.to = to;
            this.w = w;
        }
    }

    static int[][] up;
    static int[][] mx;
    static int[] depth;
    static final int LOG = 19;

    static int pathMax(int u, int v) {
        int res = 0;
        if (depth[u] < depth[v]) {
            int t = u;
            u = v;
            v = t;
        }
        int diff = depth[u] - depth[v];
        for (int j = 0; j < LOG; j++) {
            if (((diff >> j) & 1) == 1) {
                res = Math.max(res, mx[j][u]);
                u = up[j][u];
            }
        }
        if (u == v) return res;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[j][u] != up[j][v]) {
                res = Math.max(res, Math.max(mx[j][u], mx[j][v]));
                u = up[j][u];
                v = up[j][v];
            }
        }
        res = Math.max(res, Math.max(mx[0][u], mx[0][v]));
        return res;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int[] eu = new int[m];
        int[] ev = new int[m];
        int[] ew = new int[m];
        for (int i = 0; i < m; i++) {
            eu[i] = in.nextInt();
            ev[i] = in.nextInt();
            ew[i] = in.nextInt();
        }

        Integer[] order = new Integer[m];
        for (int i = 0; i < m; i++) order[i] = i;
        final int[] weights = ew;
        Arrays.sort(order, (a, b) -> Integer.compare(weights[a], weights[b]));

        int[] parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        boolean[] inMst = new boolean[m];
        List<MstEdge>[] tree = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) tree[i] = new ArrayList<>();
        for (int idx : order) {
            int ra = find(parent, eu[idx]);
            int rb = find(parent, ev[idx]);
            if (ra != rb) {
                if (size[ra] < size[rb]) {
                    int t = ra;
                    ra = rb;
                    rb = t;
                }
                parent[rb] = ra;
                size[ra] += size[rb];
                inMst[idx] = true;
                tree[eu[idx]].add(new MstEdge(ev[idx], ew[idx]));
                tree[ev[idx]].add(new MstEdge(eu[idx], ew[idx]));
            }
        }

        // Binary lifting tables over the MST (iterative stack traversal).
        up = new int[LOG][n + 1];
        mx = new int[LOG][n + 1];
        depth = new int[n + 1];
        int[] stack = new int[Math.max(n, 1)];
        int sp = 0;
        stack[sp++] = 1;
        up[0][1] = 1;
        mx[0][1] = 0;
        depth[1] = 0;
        boolean[] seen = new boolean[n + 1];
        seen[1] = true;
        while (sp > 0) {
            int u = stack[--sp];
            for (MstEdge e : tree[u]) {
                if (!seen[e.to]) {
                    seen[e.to] = true;
                    depth[e.to] = depth[u] + 1;
                    up[0][e.to] = u;
                    mx[0][e.to] = e.w;
                    stack[sp++] = e.to;
                }
            }
        }
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                int mid = up[j - 1][v];
                up[j][v] = mid == 0 ? 0 : up[j - 1][mid];
                mx[j][v] = Math.max(mx[j - 1][v], mid == 0 ? 0 : mx[j - 1][mid]);
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < m; i++) {
            boolean ok = inMst[i] || ew[i] == pathMax(eu[i], ev[i]);
            sb.append(ok ? "YES\n" : "NO\n");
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
