import java.io.*;

/** Reference solution: Path Queries II (CSES 2134). Iterative heavy-light decomposition + segment tree. */
public class Main {
    static int size;
    static int[] seg;

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        int[] val = new int[n + 1];
        for (int i = 1; i <= n; i++) val[i] = nextInt();
        int[] ea = new int[n - 1], eb = new int[n - 1], deg = new int[n + 2];
        for (int i = 0; i < n - 1; i++) { ea[i] = nextInt(); eb[i] = nextInt(); deg[ea[i]]++; deg[eb[i]]++; }
        int[] start = new int[n + 2];
        for (int i = 1; i <= n; i++) start[i + 1] = start[i] + deg[i];
        int[] adj = new int[2 * (n - 1)], fill = start.clone();
        for (int i = 0; i < n - 1; i++) { adj[fill[ea[i]]++] = eb[i]; adj[fill[eb[i]]++] = ea[i]; }

        int[] parent = new int[n + 1], depth = new int[n + 1], order = new int[n], sz = new int[n + 1], heavy = new int[n + 1];
        int head0 = 0, tail = 0;
        order[tail++] = 1; parent[1] = 0;
        while (head0 < tail) {
            int v = order[head0++];
            for (int e = start[v]; e < start[v + 1]; e++) {
                int u = adj[e];
                if (u == parent[v]) continue;
                parent[u] = v; depth[u] = depth[v] + 1; order[tail++] = u;
            }
        }
        for (int i = n - 1; i >= 0; i--) {
            int v = order[i];
            sz[v]++;
            if (parent[v] != 0) {
                sz[parent[v]] += sz[v];
                int p = parent[v];
                if (heavy[p] == 0 || sz[v] > sz[heavy[p]]) heavy[p] = v;
            }
        }
        int[] head = new int[n + 1], pos = new int[n + 1];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            int v = order[i];
            if (parent[v] != 0 && heavy[parent[v]] == v) continue; // not a chain top
            for (int u = v; u != 0; u = heavy[u]) { head[u] = v; pos[u] = cur++; }
        }
        size = 1;
        while (size < n) size <<= 1;
        seg = new int[2 * size];
        for (int v = 1; v <= n; v++) seg[size + pos[v]] = val[v];
        for (int i = size - 1; i >= 1; i--) seg[i] = Math.max(seg[2 * i], seg[2 * i + 1]);

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int t = nextInt(), a = nextInt(), b = nextInt();
            if (t == 1) {
                int p = size + pos[a];
                seg[p] = b;
                for (p >>= 1; p >= 1; p >>= 1) seg[p] = Math.max(seg[2 * p], seg[2 * p + 1]);
            } else {
                int res = 0;
                while (head[a] != head[b]) {
                    if (depth[head[a]] < depth[head[b]]) { int tmp = a; a = b; b = tmp; }
                    res = Math.max(res, query(pos[head[a]], pos[a]));
                    a = parent[head[a]];
                }
                res = Math.max(res, query(Math.min(pos[a], pos[b]), Math.max(pos[a], pos[b])));
                sb.append(res).append('\n');
            }
        }
        PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
        out.print(sb);
        out.flush();
    }

    static int query(int l, int r) {
        int res = 0;
        for (l += size, r += size + 1; l < r; l >>= 1, r >>= 1) {
            if ((l & 1) == 1) res = Math.max(res, seg[l++]);
            if ((r & 1) == 1) res = Math.max(res, seg[--r]);
        }
        return res;
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
