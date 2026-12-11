import java.io.*;
import java.util.*;

/** Reference solution: Necessary Roads (CSES 2076). Bridges via iterative DFS lowlink. */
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
        int[] eu = new int[m];
        int[] ev = new int[m];
        List<Edge>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < m; i++) {
            int a = in.nextInt(), b = in.nextInt();
            eu[i] = a;
            ev[i] = b;
            adj[a].add(new Edge(b, i));
            adj[b].add(new Edge(a, i));
        }

        int[] tin = new int[n + 1];
        int[] low = new int[n + 1];
        int[] parent = new int[n + 1];
        int[] parentEdge = new int[n + 1];
        int[] iterIdx = new int[n + 1];
        int[] stack = new int[Math.max(n, 1)];
        List<Integer> bridges = new ArrayList<>();
        int timer = 0;

        for (int start = 1; start <= n; start++) {
            if (tin[start] != 0) continue;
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
                    if (tin[v] != 0) {
                        low[u] = Math.min(low[u], tin[v]);
                    } else {
                        tin[v] = low[v] = ++timer;
                        parent[v] = u;
                        parentEdge[v] = e.id;
                        stack[sp++] = v;
                    }
                } else {
                    sp--;
                    int p = parent[u];
                    if (p != 0) {
                        if (low[u] > tin[p]) bridges.add(parentEdge[u]);
                        low[p] = Math.min(low[p], low[u]);
                    }
                }
            }
        }

        StringBuilder sb = new StringBuilder();
        sb.append(bridges.size()).append('\n');
        for (int id : bridges) {
            sb.append(eu[id]).append(' ').append(ev[id]).append('\n');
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
