import java.io.*;
import java.util.*;

/** Reference solution: Network Breakdown (CSES 1677). Offline reverse DSU. */
public class Main {
    static int find(int[] parent, int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int k = in.nextInt();
        int[] eu = new int[m];
        int[] ev = new int[m];
        Map<Long, Integer> edgeIndex = new HashMap<>();
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            eu[i] = a;
            ev[i] = b;
            long key = ((long) Math.min(a, b) << 32) | (Math.max(a, b) & 0xffffffffL);
            edgeIndex.put(key, i);
        }
        int[] breakEdge = new int[k];
        boolean[] everBreaks = new boolean[m];
        for (int i = 0; i < k; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            long key = ((long) Math.min(a, b) << 32) | (Math.max(a, b) & 0xffffffffL);
            int id = edgeIndex.get(key);
            breakEdge[i] = id;
            everBreaks[id] = true;
        }

        int[] parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        int components = n;
        // Start from the graph after all breakdowns: only edges that
        // never break are present.
        for (int i = 0; i < m; i++) {
            if (everBreaks[i]) continue;
            int ra = find(parent, eu[i]);
            int rb = find(parent, ev[i]);
            if (ra != rb) {
                if (size[ra] < size[rb]) {
                    int t = ra;
                    ra = rb;
                    rb = t;
                }
                parent[rb] = ra;
                size[ra] += size[rb];
                components--;
            }
        }

        // Re-add the broken connections in reverse order, recording the
        // component count after each breakdown on the way back.
        int[] answer = new int[k];
        for (int i = k - 1; i >= 0; i--) {
            answer[i] = components;
            int id = breakEdge[i];
            int ra = find(parent, eu[id]);
            int rb = find(parent, ev[id]);
            if (ra != rb) {
                if (size[ra] < size[rb]) {
                    int t = ra;
                    ra = rb;
                    rb = t;
                }
                parent[rb] = ra;
                size[ra] += size[rb];
                components--;
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < k; i++) {
            if (i > 0) sb.append(' ');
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
