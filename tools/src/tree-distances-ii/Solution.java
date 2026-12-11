import java.io.*;
import java.util.*;

/** Reference solution: Tree Distances II (CSES 1133). Rerooting distance sums. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt(), b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }

        // Iterative preorder from node 1 fixing parents, order and children.
        int[] parent = new int[n + 1];
        int[] order = new int[n];
        int[] stack = new int[n];
        int sp = 0, ord = 0;
        parent[1] = -1;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            order[ord++] = u;
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    stack[sp++] = v;
                }
            }
        }
        List<Integer>[] children = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) children[i] = new ArrayList<>();
        for (int u = 2; u <= n; u++) children[parent[u]].add(u);

        // Bottom-up: subtree sizes, and for each node the sum of distances
        // to nodes inside its own subtree.
        int[] size = new int[n + 1];
        long[] downSum = new long[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            size[u] = 1;
            for (int c : children[u]) {
                size[u] += size[c];
                downSum[u] += downSum[c] + size[c];
            }
        }

        // Reroot top-down: crossing an edge to a child makes that child's
        // subtree one step closer and every other node one step farther.
        long[] ans = new long[n + 1];
        ans[1] = downSum[1];
        for (int i = 0; i < n; i++) {
            int u = order[i];
            for (int c : children[u]) {
                ans[c] = ans[u] + (n - 2L * size[c]);
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            if (i > 1) sb.append(' ');
            sb.append(ans[i]);
        }
        sb.append('\n');
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            int val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
