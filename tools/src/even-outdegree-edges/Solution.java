import java.io.*;
import java.util.*;

/** Reference solution: Even Outdegree Edges (CSES 2179). DFS parity fixing. */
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
            int a = in.nextInt();
            int b = in.nextInt();
            adj[a].add(new Edge(b, i));
            adj[b].add(new Edge(a, i));
        }

        // Iterative DFS. Back edges are oriented toward their ancestor at
        // once. When a node finishes, every incident edge except its tree
        // edge to its parent is oriented, so that edge's direction is
        // chosen to make the node's outdegree even. The root of each DFS
        // tree ends with odd outdegree parity exactly when its component
        // has an odd number of edges, which is impossible to fix.
        int[] tin = new int[n + 1];
        int[] parent = new int[n + 1];
        int[] parentEdge = new int[n + 1];
        int[] iterIdx = new int[n + 1];
        int[] dirFrom = new int[m];
        int[] dirTo = new int[m];
        boolean[] outParity = new boolean[n + 1];
        int[] stack = new int[Math.max(n, 1)];
        int timer = 0;
        boolean impossible = false;

        for (int start = 1; start <= n; start++) {
            if (tin[start] != 0) continue;
            int sp = 0;
            tin[start] = ++timer;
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
                        tin[v] = ++timer;
                        parent[v] = u;
                        parentEdge[v] = e.id;
                        stack[sp++] = v;
                    } else if (tin[v] < tin[u]) {
                        dirFrom[e.id] = u;
                        dirTo[e.id] = v;
                        outParity[u] = !outParity[u];
                    }
                } else {
                    sp--;
                    int p = parent[u];
                    if (p != 0) {
                        int eid = parentEdge[u];
                        if (outParity[u]) {
                            dirFrom[eid] = u;
                            dirTo[eid] = p;
                            outParity[u] = false;
                        } else {
                            dirFrom[eid] = p;
                            dirTo[eid] = u;
                            outParity[p] = !outParity[p];
                        }
                    } else if (outParity[u]) {
                        impossible = true;
                    }
                }
            }
        }

        StringBuilder sb = new StringBuilder();
        if (impossible) {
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
