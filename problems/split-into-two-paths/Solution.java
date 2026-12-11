import java.io.*;
import java.util.*;

/** Reference solution: Split into Two Paths (CSES 3358). Path cover via matching. */
public class Main {
    static final class HopcroftKarp {
        static final int INF = 1000000000;
        final int nLeft, nRight;
        final ArrayList<Integer>[] adj;
        final int[] dist, pairU, pairV;

        @SuppressWarnings("unchecked")
        HopcroftKarp(int nLeft, int nRight) {
            this.nLeft = nLeft;
            this.nRight = nRight;
            this.adj = new ArrayList[nLeft + 1];
            for (int i = 1; i <= nLeft; i++) adj[i] = new ArrayList<>();
            this.dist = new int[nLeft + 1];
            this.pairU = new int[nLeft + 1];
            this.pairV = new int[nRight + 1];
        }

        void addEdge(int u, int v) {
            adj[u].add(v);
        }

        boolean bfs() {
            int[] queue = new int[nLeft + 1];
            int qh = 0, qt = 0;
            for (int u = 1; u <= nLeft; u++) {
                if (pairU[u] == 0) {
                    dist[u] = 0;
                    queue[qt++] = u;
                } else {
                    dist[u] = INF;
                }
            }
            dist[0] = INF;
            while (qh < qt) {
                int u = queue[qh++];
                if (dist[u] < dist[0]) {
                    for (int v : adj[u]) {
                        int pu = pairV[v];
                        if (dist[pu] == INF) {
                            dist[pu] = dist[u] + 1;
                            queue[qt++] = pu;
                        }
                    }
                }
            }
            return dist[0] != INF;
        }

        boolean dfs(int u) {
            if (u == 0) return true;
            for (int v : adj[u]) {
                int pu = pairV[v];
                if (dist[pu] == dist[u] + 1 && dfs(pu)) {
                    pairU[u] = v;
                    pairV[v] = u;
                    return true;
                }
            }
            dist[u] = INF;
            return false;
        }

        int maxMatching(int target) {
            int matching = 0;
            while (matching < target && bfs()) {
                for (int u = 1; u <= nLeft; u++) {
                    if (pairU[u] == 0 && dfs(u)) {
                        matching++;
                        if (matching >= target) break;
                    }
                }
            }
            return matching;
        }
    }

    public static void main(String[] args) throws Exception {
        Thread thread = new Thread(null, () -> {
            try {
                solve();
            } catch (IOException e) {
                throw new UncheckedIOException(e);
            }
        }, "main", 1 << 27);
        thread.start();
        thread.join();
    }

    static void solve() throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        HopcroftKarp hk = new HopcroftKarp(n, n);
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            hk.addEdge(a, b);
        }

        int target = Math.max(n - 2, 0);
        int matching = hk.maxMatching(target);
        StringBuilder sb = new StringBuilder();
        if (matching < target) {
            sb.append("NO\n");
            System.out.print(sb);
            return;
        }

        ArrayList<ArrayList<Integer>> paths = new ArrayList<>();
        for (int v = 1; v <= n; v++) {
            if (hk.pairV[v] == 0) {
                ArrayList<Integer> path = new ArrayList<>();
                for (int cur = v; cur != 0; cur = hk.pairU[cur]) path.add(cur);
                paths.add(path);
            }
        }
        while (paths.size() < 2) paths.add(new ArrayList<>());

        sb.append("YES\n");
        for (int i = 0; i < 2; i++) {
            ArrayList<Integer> path = paths.get(i);
            sb.append(path.size());
            for (int v : path) sb.append(' ').append(v);
            sb.append('\n');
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
