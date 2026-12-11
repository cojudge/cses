import java.io.*;
import java.util.*;

/** Reference solution: Tree Diameter (CSES 1131). Heights in one bottom-up pass. */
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

        // height[u] = longest downward path starting at u. The diameter
        // candidate at u combines its two longest child branches.
        int[] height = new int[n + 1];
        int diameter = 0;
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            int top1 = 0, top2 = 0;
            for (int v : adj[u]) {
                if (v == parent[u]) continue;
                int cand = height[v] + 1;
                if (cand > top1) { top2 = top1; top1 = cand; }
                else if (cand > top2) { top2 = cand; }
            }
            height[u] = top1;
            diameter = Math.max(diameter, top1 + top2);
        }
        System.out.println(diameter);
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
