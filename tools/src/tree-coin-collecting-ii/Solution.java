import java.io.*;
import java.util.*;

/**
 * Reference solution: Tree Coin Collecting II (CSES 3149).
 * Root at a coin: the coin subtree T is the set of nodes whose subtree has a coin, and every other node
 * attaches to T at its nearest ancestor in T. Distances via binary lifting LCA.
 */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        boolean[] coin = new boolean[n + 1];
        int root = 1;
        for (int i = 1; i <= n; i++) { coin[i] = nextInt() == 1; if (coin[i]) root = i; }
        int[] ea = new int[n - 1], eb = new int[n - 1], start = new int[n + 2];
        for (int i = 0; i < n - 1; i++) { ea[i] = nextInt(); eb[i] = nextInt(); start[ea[i] + 1]++; start[eb[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[2 * (n - 1)];
        for (int i = 0; i < n - 1; i++) { adj[pos[ea[i]]++] = eb[i]; adj[pos[eb[i]]++] = ea[i]; }
        final int LOG = 18;
        int[][] up = new int[LOG][n + 1];
        int[] depth = new int[n + 1], order = new int[n];
        boolean[] seen = new boolean[n + 1];
        int head = 0, tail = 0;
        order[tail++] = root; seen[root] = true; up[0][root] = root;
        while (head < tail) {
            int v = order[head++];
            for (int j = start[v]; j < start[v + 1]; j++) {
                int u = adj[j];
                if (!seen[u]) { seen[u] = true; up[0][u] = v; depth[u] = depth[v] + 1; order[tail++] = u; }
            }
        }
        boolean[] inT = coin.clone();
        for (int i = n - 1; i > 0; i--) { int v = order[i]; if (inT[v]) inT[up[0][v]] = true; }
        long edgesT = -1;
        for (int v = 1; v <= n; v++) if (inT[v]) edgesT++;
        int[] attach = new int[n + 1], toT = new int[n + 1];
        for (int i = 0; i < n; i++) {
            int v = order[i];
            if (inT[v]) { attach[v] = v; toT[v] = 0; }
            else { attach[v] = attach[up[0][v]]; toT[v] = toT[up[0][v]] + 1; }
        }
        for (int j = 1; j < LOG; j++) for (int v = 1; v <= n; v++) up[j][v] = up[j - 1][up[j - 1][v]];
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int a = nextInt(), b = nextInt();
            // LCA
            int x = a, y = b;
            if (depth[x] < depth[y]) { int tmp = x; x = y; y = tmp; }
            for (int j = LOG - 1; j >= 0; j--) if (depth[x] - (1 << j) >= depth[y]) x = up[j][x];
            if (x != y) {
                for (int j = LOG - 1; j >= 0; j--) if (up[j][x] != up[j][y]) { x = up[j][x]; y = up[j][y]; }
                x = up[0][x];
            }
            long dab = depth[a] + depth[b] - 2L * depth[x];
            long edges;
            if (attach[a] != attach[b]) edges = edgesT + toT[a] + toT[b];
            else edges = edgesT + (toT[a] + toT[b] + dab) / 2; // union of three paths between a, b and the attach node
            sb.append(2 * edges - dab).append('\n');
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
