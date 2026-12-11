import java.io.*;
import java.util.*;

/** Reference solution: Tree Distances I (CSES 1132). Rerooting heights. */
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

        // down[u]: longest downward path from u into its subtree.
        int[] down = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i], best = 0;
            for (int c : children[u]) best = Math.max(best, down[c] + 1);
            down[u] = best;
        }

        // Reroot top-down. up[u] is the longest path from u that leaves
        // u's subtree (0 for the root, meaning "just u itself").
        int[] up = new int[n + 1];
        int[] ans = new int[n + 1];
        ans[1] = down[1];
        for (int i = 0; i < n; i++) {
            int u = order[i];
            int top1 = 0, top2 = 0;
            for (int c : children[u]) {
                int cand = down[c] + 1;
                if (cand > top1) { top2 = top1; top1 = cand; }
                else if (cand > top2) { top2 = cand; }
            }
            ans[u] = Math.max(top1, up[u]);
            for (int c : children[u]) {
                int sibling = (down[c] + 1 == top1) ? top2 : top1;
                up[c] = 1 + Math.max(Math.max(up[u], sibling), 0);
                ans[c] = Math.max(down[c], up[c]);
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
