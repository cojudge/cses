import java.io.*;
import java.util.*;

/** Reference solution: Finding a Centroid (CSES 2079). Move to heavy side. */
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

        // Root the tree at 1 iteratively and compute subtree sizes.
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
        int[] size = new int[n + 1];
        Arrays.fill(size, 1);
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            if (parent[u] > 0) size[parent[u]] += size[u];
        }

        // Walk from the root to a neighbour whose side holds more than
        // n / 2 nodes; stop where no side is that large: a centroid.
        int limit = n / 2;
        int cur = 1;
        boolean moved = true;
        while (moved) {
            moved = false;
            for (int v : adj[cur]) {
                int side = (v == parent[cur]) ? n - size[cur] : size[v];
                if (side > limit) {
                    cur = v;
                    moved = true;
                    break;
                }
            }
        }
        System.out.print(cur + "\n");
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
