import java.io.*;
import java.util.*;

/** Reference solution: Visiting Cities (CSES 1203). Shortest-path DAG dominators. */
public class Main {
    static final long INF = (long) 4e18;
    static final int LOG = 19;

    static final class Edge {
        final int to;
        final int w;

        Edge(int to, int w) {
            this.to = to;
            this.w = w;
        }
    }

    static long[] dijkstra(int n, List<Edge>[] adj, int src) {
        long[] dist = new long[n + 1];
        Arrays.fill(dist, INF);
        PriorityQueue<long[]> pq = new PriorityQueue<>((a, b) -> Long.compare(a[0], b[0]));
        dist[src] = 0;
        pq.add(new long[]{0, src});
        while (!pq.isEmpty()) {
            long[] cur = pq.poll();
            long d = cur[0];
            int u = (int) cur[1];
            if (d != dist[u]) continue;
            for (Edge e : adj[u]) {
                long nd = d + e.w;
                if (nd < dist[e.to]) {
                    dist[e.to] = nd;
                    pq.add(new long[]{nd, e.to});
                }
            }
        }
        return dist;
    }

    // Immediate dominators in a DAG rooted at root, processing vertices
    // in topological order (starting with the root). The immediate
    // dominator of a vertex is the LCA, in the dominator tree built so
    // far, of all its predecessors.
    static int[] dagDominators(List<Integer>[] dag, List<Integer>[] rdag, int n, int root, int[] topo) {
        int[] idom = new int[n + 1];
        int[] depth = new int[n + 1];
        int[][] up = new int[LOG][n + 1];
        idom[root] = root;
        depth[root] = 0;
        for (int j = 0; j < LOG; j++) up[j][root] = root;
        for (int v : topo) {
            if (v == root) continue;
            int newIdom = -1;
            for (int p : rdag[v]) {
                if (idom[p] == 0) continue;
                newIdom = newIdom == -1 ? p : lcaDom(newIdom, p, depth, up);
            }
            if (newIdom == -1) continue;
            idom[v] = newIdom;
            depth[v] = depth[newIdom] + 1;
            up[0][v] = newIdom;
            for (int j = 1; j < LOG; j++) up[j][v] = up[j - 1][ up[j - 1][v] ];
        }
        return idom;
    }

    static int lcaDom(int a, int b, int[] depth, int[][] up) {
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

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Edge>[] adj = new ArrayList[n + 1];
        List<Edge>[] radj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) {
            adj[i] = new ArrayList<>();
            radj[i] = new ArrayList<>();
        }
        int[] eu = new int[m];
        int[] ev = new int[m];
        int[] ew = new int[m];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            int c = in.nextInt();
            eu[i] = a;
            ev[i] = b;
            ew[i] = c;
            adj[a].add(new Edge(b, c));
            radj[b].add(new Edge(a, c));
        }

        long[] dist1 = dijkstra(n, adj, 1);
        long[] distN = dijkstra(n, radj, n);
        long D = dist1[n];

        List<Integer>[] dag = new ArrayList[n + 1];
        List<Integer>[] rdag = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) {
            dag[i] = new ArrayList<>();
            rdag[i] = new ArrayList<>();
        }
        for (int i = 0; i < m; i++) {
            int u = eu[i], v = ev[i], w = ew[i];
            if (dist1[u] == INF || distN[v] == INF) continue;
            if (dist1[u] + w + distN[v] == D) {
                dag[u].add(v);
                rdag[v].add(u);
            }
        }
        ArrayList<Integer> relList = new ArrayList<>();
        for (int v = 1; v <= n; v++) {
            if (dist1[v] != INF && distN[v] != INF && dist1[v] + distN[v] == D) relList.add(v);
        }
        Integer[] relBoxed = relList.toArray(new Integer[0]);
        final long[] d1 = dist1;
        Arrays.sort(relBoxed, (a, b) -> Long.compare(d1[a], d1[b]));
        int[] topo = new int[relBoxed.length];
        for (int i = 0; i < relBoxed.length; i++) topo[i] = relBoxed[i];
        int[] revTopo = new int[topo.length];
        for (int i = 0; i < topo.length; i++) revTopo[i] = topo[topo.length - 1 - i];

        int[] idomF = dagDominators(dag, rdag, n, 1, topo);
        int[] idomR = dagDominators(rdag, dag, n, n, revTopo);

        boolean[] inF = new boolean[n + 1];
        boolean[] inR = new boolean[n + 1];
        for (int cur = n; cur != 0; ) {
            inF[cur] = true;
            if (cur == 1) break;
            cur = idomF[cur];
        }
        for (int cur = 1; cur != 0; ) {
            inR[cur] = true;
            if (cur == n) break;
            cur = idomR[cur];
        }
        StringBuilder sb = new StringBuilder();
        int k = 0;
        for (int v = 1; v <= n; v++) if (inF[v] && inR[v]) k++;
        sb.append(k).append('\n');
        boolean first = true;
        for (int v = 1; v <= n; v++) {
            if (inF[v] && inR[v]) {
                if (!first) sb.append(' ');
                sb.append(v);
                first = false;
            }
        }
        if (k > 0) sb.append('\n');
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
