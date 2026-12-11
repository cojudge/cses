import java.io.*;
import java.util.*;

/** Reference solution: Strongly Connected Edges (CSES 2177). DFS orientation. */
public class Main {
    static final class Edge {
        final int to;
        final int id;

        Edge(int to, int id) {
            this.to = to;
            this.id = id;
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Edge>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        int[] eu = new int[m];
        int[] ev = new int[m];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            eu[i] = a;
            ev[i] = b;
            adj[a].add(new Edge(b, i));
            adj[b].add(new Edge(a, i));
        }

        // Iterative DFS (explicit frames): orient tree edges away from the
        // root and back edges toward their ancestor. Lowlink values detect
        // bridges; a strongly connected orientation exists iff the graph
        // is connected and bridgeless.
        int[] tin = new int[n + 1];
        int[] low = new int[n + 1];
        int[] parent = new int[n + 1];
        int[] parentEdge = new int[n + 1];
        int[] iterIdx = new int[n + 1];
        int[] dirFrom = new int[m];
        int[] dirTo = new int[m];
        int[] stack = new int[Math.max(n, 1)];
        int timer = 0;
        int roots = 0;
        boolean hasBridge = false;

        for (int start = 1; start <= n; start++) {
            if (tin[start] != 0) continue;
            roots++;
            int sp = 0;
            tin[start] = low[start] = ++timer;
            parent[start] = 0;
            parentEdge[start] = -1;
            stack[sp++] = start;
            while (sp > 0) {
                int u = stack[sp - 1];
                if (iterIdx[u] < adj[u].size()) {
                    Edge e = adj[u].get(iterIdx[u]++);
                    if (e.id == parentEdge[u]) continue;
                    int v = e.to;
                    if (tin[v] == 0) {
                        tin[v] = low[v] = ++timer;
                        parent[v] = u;
                        parentEdge[v] = e.id;
                        dirFrom[e.id] = u;
                        dirTo[e.id] = v;
                        stack[sp++] = v;
                    } else if (tin[v] < tin[u]) {
                        dirFrom[e.id] = u;
                        dirTo[e.id] = v;
                        low[u] = Math.min(low[u], tin[v]);
                    }
                } else {
                    sp--;
                    int p = parent[u];
                    if (p != 0) {
                        if (low[u] > tin[p]) hasBridge = true;
                        low[p] = Math.min(low[p], low[u]);
                    }
                }
            }
        }

        StringBuilder sb = new StringBuilder();
        if (hasBridge || roots > 1) {
            sb.append("IMPOSSIBLE\n");
        } else {
            for (int i = 0; i < m; i++) {
                sb.append(dirFrom[i]).append(' ').append(dirTo[i]).append('\n');
            }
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
