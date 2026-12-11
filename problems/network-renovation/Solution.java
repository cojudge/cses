import java.io.*;
import java.util.*;

/** Reference solution: Network Renovation (CSES 1704). Pair opposite leaves in DFS order. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }

        // Leaves in iterative DFS preorder (a circular order around the tree).
        int[] parent = new int[n + 1];
        int[] stack = new int[Math.max(n, 1)];
        int sp = 0;
        parent[1] = -1;
        stack[sp++] = 1;
        List<Integer> leaves = new ArrayList<>();
        while (sp > 0) {
            int u = stack[--sp];
            if (adj[u].size() == 1) leaves.add(u);
            // Push neighbours in reverse order to visit in adjacency order.
            for (int i = adj[u].size() - 1; i >= 0; i--) {
                int v = adj[u].get(i);
                if (v != parent[u]) {
                    parent[v] = u;
                    stack[sp++] = v;
                }
            }
        }
        if (n == 1) leaves.add(1);

        int L = leaves.size();
        int k = (L + 1) / 2;
        StringBuilder sb = new StringBuilder();
        sb.append(k).append('\n');
        for (int i = 0; i < k; i++) {
            int a = leaves.get(i);
            int b = leaves.get((i + L / 2) % L);
            sb.append(a).append(' ').append(b).append('\n');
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
