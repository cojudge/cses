import java.io.*;

/** Reference solution: Fixed-Length Paths II (CSES 2081). Iterative centroid decomposition; counts paths with lo <= length <= hi as F(hi) - F(lo - 1). */
public class Main {
    static int[] start, adj, bfs, par, dep, sz, cnt, sub, pref;
    static boolean[] removed;

    public static void main(String[] args) throws IOException {
        int n = nextInt(); int lo = nextInt(), hi = nextInt();
        int[] ea = new int[Math.max(n - 1, 0)], eb = new int[Math.max(n - 1, 0)], deg = new int[n + 2];
        for (int i = 0; i < n - 1; i++) { ea[i] = nextInt(); eb[i] = nextInt(); deg[ea[i]]++; deg[eb[i]]++; }
        start = new int[n + 2];
        for (int i = 1; i <= n; i++) start[i + 1] = start[i] + deg[i];
        adj = new int[Math.max(2 * (n - 1), 1)];
        int[] fill = start.clone();
        for (int i = 0; i < n - 1; i++) { adj[fill[ea[i]]++] = eb[i]; adj[fill[eb[i]]++] = ea[i]; }
        bfs = new int[n]; par = new int[n + 1]; dep = new int[n + 1]; sz = new int[n + 1];
        cnt = new int[n + 1]; sub = new int[n + 1]; pref = new int[n + 1];
        removed = new boolean[n + 1];

        long total = 0;
        int[] stack = new int[n + 1];
        int sp = 0;
        stack[sp++] = 1;
        while (sp > 0) {
            int root = stack[--sp];
            // collect the component of root
            int m = collect(root, 0);
            for (int i = m - 1; i >= 0; i--) { int v = bfs[i]; sz[v] = 1; }
            for (int i = m - 1; i > 0; i--) { int v = bfs[i]; sz[par[v]] += sz[v]; }
            int c = root;
            while (true) {
                int next = -1;
                for (int e = start[c]; e < start[c + 1]; e++) {
                    int u = adj[e];
                    if (!removed[u] && u != par[c] && sz[u] * 2 > m) { next = u; break; }
                }
                if (next < 0) break;
                c = next;
            }
            // count paths through c
            int maxD = 0;
            cnt[0] = 1;
            long fHi = 0, fLo = 0;
            for (int e = start[c]; e < start[c + 1]; e++) {
                int u = adj[e];
                if (removed[u]) continue;
                int s = collect(u, c); // depths relative to u start at 0
                int md = 0;
                for (int i = 0; i < s; i++) { int dd = dep[bfs[i]] + 1; sub[dd]++; if (dd > md) md = dd; }
                fHi -= pairs(sub, md, hi);
                fLo -= pairs(sub, md, lo - 1);
                for (int dd = 1; dd <= md; dd++) { cnt[dd] += sub[dd]; sub[dd] = 0; }
                if (md > maxD) maxD = md;
            }
            fHi += pairs(cnt, maxD, hi) - 1;
            fLo += pairs(cnt, maxD, lo - 1) - 1;
            total += (fHi - fLo) / 2;
            for (int dd = 0; dd <= maxD; dd++) cnt[dd] = 0;
            removed[c] = true;
            for (int e = start[c]; e < start[c + 1]; e++) if (!removed[adj[e]]) stack[sp++] = adj[e];
        }
        System.out.println(total);
    }

    /** Ordered pairs (x, y), x = y allowed, with depth[x] + depth[y] <= K, from counts a[0..D]. */
    static long pairs(int[] a, int D, int K) {
        if (K < 0) return 0;
        pref[0] = a[0];
        for (int i = 1; i <= D; i++) pref[i] = pref[i - 1] + a[i];
        long r = 0;
        for (int d = 0; d <= D && d <= K; d++) r += (long) a[d] * pref[Math.min(K - d, D)];
        return r;
    }

    /** BFS over non-removed nodes from s (not crossing into p); fills bfs[], par[], dep[]; returns count. */
    static int collect(int s, int p) {
        int h = 0, t = 0;
        bfs[t++] = s; par[s] = p; dep[s] = 0;
        while (h < t) {
            int v = bfs[h++];
            for (int e = start[v]; e < start[v + 1]; e++) {
                int u = adj[e];
                if (u == par[v] || removed[u]) continue;
                par[u] = v; dep[u] = dep[v] + 1; bfs[t++] = u;
            }
        }
        return t;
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
