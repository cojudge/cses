import java.io.*;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.PriorityQueue;

/**
 * Reference solution: Grid Puzzle II (CSES 2131).
 *
 * Min-cost flow on the bipartite network of Grid Puzzle I with
 * row->column edges at cost -c[i][j]: a minimum-cost flow of value
 * sum(a) maximizes the collected coins. Solved with successive
 * shortest paths (Dijkstra with potentials; the true shortest-path
 * cost of each augmentation is potential[t] after the update, since
 * potential[source] remains 0).
 */
public class Main {
    static final class MinCostMaxFlow {
        static final class Edge {
            int to, rev, cap;
            long cost;
            Edge(int to, int rev, int cap, long cost) {
                this.to = to;
                this.rev = rev;
                this.cap = cap;
                this.cost = cost;
            }
        }
        final int n;
        final ArrayList<Edge>[] graph;
        final long[] potential, dist;
        final int[] prevv, preve;

        @SuppressWarnings("unchecked")
        MinCostMaxFlow(int n) {
            this.n = n;
            graph = new ArrayList[n];
            for (int i = 0; i < n; i++) graph[i] = new ArrayList<>();
            potential = new long[n];
            dist = new long[n];
            prevv = new int[n];
            preve = new int[n];
        }

        void addEdge(int fr, int to, int cap, long cost) {
            Edge fwd = new Edge(to, graph[to].size(), cap, cost);
            Edge rev = new Edge(fr, graph[fr].size(), 0, -cost);
            graph[fr].add(fwd);
            graph[to].add(rev);
        }

        // Returns {flow, cost}.
        long[] minCostFlow(int s, int t, int maxf) {
            long flow = 0;
            long cost = 0;
            while (flow < maxf) {
                PriorityQueue<long[]> pq = new PriorityQueue<>((p, q) -> Long.compare(p[0], q[0]));
                Arrays.fill(dist, Long.MAX_VALUE);
                dist[s] = 0;
                pq.add(new long[] {0, s});
                while (!pq.isEmpty()) {
                    long[] cur = pq.poll();
                    int v = (int) cur[1];
                    if (dist[v] < cur[0]) continue;
                    for (int i = 0; i < graph[v].size(); i++) {
                        Edge e = graph[v].get(i);
                        if (e.cap <= 0) continue;
                        long nd = dist[v] + e.cost + potential[v] - potential[e.to];
                        if (dist[e.to] > nd) {
                            dist[e.to] = nd;
                            prevv[e.to] = v;
                            preve[e.to] = i;
                            pq.add(new long[] {nd, e.to});
                        }
                    }
                }
                if (dist[t] == Long.MAX_VALUE) break;
                for (int v = 0; v < n; v++) {
                    if (dist[v] < Long.MAX_VALUE) potential[v] += dist[v];
                }
                int d = (int) (maxf - flow);
                for (int v = t; v != s; v = prevv[v]) {
                    d = Math.min(d, graph[prevv[v]].get(preve[v]).cap);
                }
                flow += d;
                cost += (long) d * potential[t];
                for (int v = t; v != s; v = prevv[v]) {
                    Edge e = graph[prevv[v]].get(preve[v]);
                    e.cap -= d;
                    graph[v].get(e.rev).cap += d;
                }
            }
            return new long[] {flow, cost};
        }

        int residualCap(int fr, int to) {
            for (Edge e : graph[fr]) if (e.to == to) return e.cap;
            return -1;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] a = new int[n];
        int[] b = new int[n];
        long sumA = 0;
        for (int i = 0; i < n; i++) {
            a[i] = nextInt(in);
            sumA += a[i];
        }
        for (int j = 0; j < n; j++) b[j] = nextInt(in);
        int[][] c = new int[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) c[i][j] = nextInt(in);

        int source = 0;
        int rowStart = 1;
        int colStart = 1 + n;
        int sink = 1 + 2 * n;
        MinCostMaxFlow mcmf = new MinCostMaxFlow(sink + 1);
        for (int i = 0; i < n; i++) mcmf.addEdge(source, rowStart + i, a[i], 0);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                mcmf.addEdge(rowStart + i, colStart + j, 1, -(long) c[i][j]);
            }
        }
        for (int j = 0; j < n; j++) mcmf.addEdge(colStart + j, sink, b[j], 0);

        long[] res = mcmf.minCostFlow(source, sink, (int) sumA);
        if (res[0] != sumA) {
            System.out.println(-1);
            return;
        }
        StringBuilder out = new StringBuilder();
        out.append(-res[1]).append('\n');
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int residual = mcmf.residualCap(rowStart + i, colStart + j);
                out.append(residual == 0 ? 'X' : '.');
            }
            out.append('\n');
        }
        System.out.print(out);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
