import java.io.*;
import java.util.*;

/** Reference solution: Reachable Nodes (CSES 2138). Bitsets in reverse topological order. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        for (int i = 0; i < m; i++) {
            int a = in.nextInt(), b = in.nextInt();
            adj[a].add(b);
        }
        // Deduplicate successors so predecessor counts below are exact.
        for (int u = 1; u <= n; u++) {
            Collections.sort(adj[u]);
            for (int i = adj[u].size() - 1; i > 0; i--) {
                if (adj[u].get(i).equals(adj[u].get(i - 1))) adj[u].remove(i);
            }
        }

        int[] indeg = new int[n + 1];
        for (int u = 1; u <= n; u++) {
            for (int v : adj[u]) indeg[v]++;
        }
        int[] predRemaining = indeg.clone();

        // Kahn topological order (iterative queue).
        int[] order = new int[n];
        int[] queue = new int[n];
        int qh = 0, qt = 0, ord = 0;
        for (int i = 1; i <= n; i++) {
            if (indeg[i] == 0) queue[qt++] = i;
        }
        while (qh < qt) {
            int u = queue[qh++];
            order[ord++] = u;
            for (int v : adj[u]) {
                if (--indeg[v] == 0) queue[qt++] = v;
            }
        }

        // Reverse topological sweep: reachable[u] = {u} union of the
        // reachable sets of its successors. A successor's bitset is
        // dropped once its last predecessor has been merged.
        int words = (n + 63) / 64;
        long[][] bits = new long[n + 1][];
        int[] answer = new int[n + 1];
        for (int idx = n - 1; idx >= 0; idx--) {
            int u = order[idx];
            long[] own = new long[words];
            own[(u - 1) >> 6] |= 1L << ((u - 1) & 63);
            for (int v : adj[u]) {
                long[] bv = bits[v];
                for (int w = 0; w < words; w++) own[w] |= bv[w];
                if (--predRemaining[v] == 0) bits[v] = null;
            }
            int cnt = 0;
            for (long w : own) cnt += Long.bitCount(w);
            answer[u] = cnt;
            if (predRemaining[u] > 0) bits[u] = own;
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
