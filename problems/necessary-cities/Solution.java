import java.io.*;
import java.util.*;

/** Reference solution: Necessary Cities (CSES 2077). Articulation points, iterative DFS. */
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
        for (int i = 0; i < m; i++) {
            int a = in.nextInt(), b = in.nextInt();
            adj[a].add(new Edge(b, i));
            adj[b].add(new Edge(a, i));
        }

        // Iterative DFS with explicit stack frames. tin/low are discovery
        // and lowlink times; a finished child v of a non-root parent p
        // makes p an articulation point when low[v] >= tin[p]. The root
        // is one exactly when it has more than one DFS child.
        int[] tin = new int[n + 1];
        int[] low = new int[n + 1];
        int[] parent = new int[n + 1];
        int[] parentEdge = new int[n + 1];
        int[] iterIdx = new int[n + 1];
        int[] children = new int[n + 1];
        boolean[] marked = new boolean[n + 1];
        int[] stack = new int[Math.max(n, 1)];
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
                        children[u]++;
                        stack[sp++] = v;
                    }
                } else {
                    sp--;
                    int p = parent[u];
                    if (p != 0) {
                        if (parent[p] != 0 && low[u] >= tin[p]) marked[p] = true;
                        low[p] = Math.min(low[p], low[u]);
                    }
                }
            }
            if (children[start] > 1) marked[start] = true;
        }

        StringBuilder sb = new StringBuilder();
        int k = 0;
        for (int i = 1; i <= n; i++) if (marked[i]) k++;
        sb.append(k).append('\n');
        boolean first = true;
        for (int i = 1; i <= n; i++) {
            if (marked[i]) {
                if (!first) sb.append(' ');
                sb.append(i);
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
