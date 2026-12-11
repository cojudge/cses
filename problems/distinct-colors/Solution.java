import java.io.*;
import java.util.*;

/** Reference solution: Distinct Colors (CSES 1139). Small-to-large sets. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int[] color = new int[n + 1];
        for (int i = 1; i <= n; i++) color[i] = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt(), b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }

        // Iterative order from the root; parents appear before children.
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

        // Bottom-up: reuse the largest child set for each node and merge
        // the smaller child sets into it (small-to-large merging).
        @SuppressWarnings("unchecked")
        HashSet<Integer>[] sets = new HashSet[n + 1];
        int[] answer = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            HashSet<Integer> big = null;
            for (int v : adj[u]) {
                if (v != parent[u] && (big == null || sets[v].size() > big.size())) {
                    big = sets[v];
                }
            }
            if (big == null) big = new HashSet<>();
            big.add(color[u]);
            for (int v : adj[u]) {
                if (v != parent[u] && sets[v] != big) {
                    big.addAll(sets[v]);
                    sets[v] = null;
                }
            }
            sets[u] = big;
            answer[u] = big.size();
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            if (i > 1) sb.append(' ');
            sb.append(answer[i]);
        }
        sb.append('\n');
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
