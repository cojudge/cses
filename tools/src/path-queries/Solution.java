import java.io.*;
import java.util.*;

/** Reference solution: Path Queries (CSES 1138). Euler tour + range-add BIT. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        long[] value = new long[n + 1];
        for (int i = 1; i <= n; i++) value[i] = in.nextLong();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < n - 1; i++) {
            int a = in.nextInt(), b = in.nextInt();
            adj[a].add(b);
            adj[b].add(a);
        }

        // Iterative depth-first order from the root. In this order the
        // subtree of u is the contiguous range tin[u] .. tin[u] + size[u] - 1.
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
        int[] tin = new int[n + 1];
        for (int i = 0; i < n; i++) tin[order[i]] = i;
        int[] size = new int[n + 1];
        Arrays.fill(size, 1);
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            if (parent[u] > 0) size[parent[u]] += size[u];
        }

        // Range-add, point-query Fenwick: adding value[s] to the whole
        // subtree range of s makes a point query at t equal to the sum on
        // the root-to-t path.
        Fenwick bit = new Fenwick(n);
        for (int i = 1; i <= n; i++) {
            int l = tin[i], r = tin[i] + size[i] - 1;
            bit.add(l, value[i]);
            if (r + 1 < n) bit.add(r + 1, -value[i]);
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int type = in.nextInt();
            if (type == 1) {
                int s = in.nextInt();
                long x = in.nextLong();
                long delta = x - value[s];
                value[s] = x;
                int l = tin[s], r = tin[s] + size[s] - 1;
                bit.add(l, delta);
                if (r + 1 < n) bit.add(r + 1, -delta);
            } else {
                int s = in.nextInt();
                sb.append(bit.sum(tin[s])).append('\n');
            }
        }
        System.out.print(sb);
    }

    static final class Fenwick {
        private final long[] bit;
        private final int n;

        Fenwick(int n) {
            this.n = n;
            this.bit = new long[n + 1];
        }

        void add(int idx, long delta) {  // 0-based position
            for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
        }

        long sum(int idx) {  // sum of positions 0..idx
            long s = 0;
            for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
            return s;
        }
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
