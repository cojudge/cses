import java.io.*;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;

/**
 * Reference solution: Grid Puzzle I (CSES 2432).
 *
 * Bipartite b-matching between rows and columns: source -> row i
 * (capacity a[i]), row i -> column j (capacity 1), column j -> sink
 * (capacity b[j]). A flow saturating the total demand exists iff a
 * valid grid exists; read the row->column flows back as X cells.
 */
public class Main {
    static final class Dinic {
        static final class Edge {
            int to, rev, cap;
            Edge(int to, int rev, int cap) {
                this.to = to;
                this.rev = rev;
                this.cap = cap;
            }
        }
        final int n;
        final ArrayList<Edge>[] graph;
        final int[] level, it;

        @SuppressWarnings("unchecked")
        Dinic(int n) {
            this.n = n;
            graph = new ArrayList[n];
            for (int i = 0; i < n; i++) graph[i] = new ArrayList<>();
            level = new int[n];
            it = new int[n];
        }

        void addEdge(int fr, int to, int cap) {
            Edge fwd = new Edge(to, graph[to].size(), cap);
            Edge rev = new Edge(fr, graph[fr].size(), 0);
            graph[fr].add(fwd);
            graph[to].add(rev);
        }

        boolean bfs(int s, int t) {
            Arrays.fill(level, -1);
            ArrayDeque<Integer> q = new ArrayDeque<>();
            level[s] = 0;
            q.add(s);
            while (!q.isEmpty()) {
                int v = q.poll();
                for (Edge e : graph[v]) {
                    if (e.cap > 0 && level[e.to] < 0) {
                        level[e.to] = level[v] + 1;
                        q.add(e.to);
                    }
                }
            }
            return level[t] >= 0;
        }

        int dfs(int v, int t, int f) {
            if (v == t) return f;
            for (int i = it[v]; i < graph[v].size(); i++, it[v] = i) {
                Edge e = graph[v].get(i);
                if (e.cap > 0 && level[v] < level[e.to]) {
                    int d = dfs(e.to, t, Math.min(f, e.cap));
                    if (d > 0) {
                        e.cap -= d;
                        graph[e.to].get(e.rev).cap += d;
                        return d;
                    }
                }
            }
            return 0;
        }

        int maxFlow(int s, int t) {
            int flow = 0;
            while (bfs(s, t)) {
                Arrays.fill(it, 0);
                int f;
                while ((f = dfs(s, t, Integer.MAX_VALUE)) > 0) flow += f;
            }
            return flow;
        }

        // Residual capacity of the edge from->to added earlier.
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
        long sumA = 0, sumB = 0;
        for (int i = 0; i < n; i++) {
            a[i] = nextInt(in);
            sumA += a[i];
        }
        for (int j = 0; j < n; j++) {
            b[j] = nextInt(in);
            sumB += b[j];
        }
        if (sumA != sumB) {
            System.out.println(-1);
            return;
        }

        int source = 0;
        int rowStart = 1;
        int colStart = 1 + n;
        int sink = 1 + 2 * n;
        Dinic dinic = new Dinic(sink + 1);
        for (int i = 0; i < n; i++) dinic.addEdge(source, rowStart + i, a[i]);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                dinic.addEdge(rowStart + i, colStart + j, 1);
            }
        }
        for (int j = 0; j < n; j++) dinic.addEdge(colStart + j, sink, b[j]);

        int flow = dinic.maxFlow(source, sink);
        if (flow != sumA) {
            System.out.println(-1);
            return;
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int residual = dinic.residualCap(rowStart + i, colStart + j);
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
