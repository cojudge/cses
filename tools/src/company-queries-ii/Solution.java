import java.io.*;
import java.util.*;

/** Reference solution: Company Queries II (CSES 1688). Binary lifting LCA. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        List<Integer>[] children = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) children[i] = new ArrayList<>();
        for (int employee = 2; employee <= n; employee++) {
            int boss = in.nextInt();
            children[boss].add(employee);
        }

        int LOG = 1;
        while ((1 << LOG) <= n) LOG++;
        int[][] up = new int[n + 1][LOG];
        int[] depth = new int[n + 1];

        // Iterative walk from the general director setting depths and
        // direct bosses (no recursion on a chain-shaped hierarchy).
        int[] stack = new int[n];
        int sp = 0;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            for (int v : children[u]) {
                depth[v] = depth[u] + 1;
                up[v][0] = u;
                stack[sp++] = v;
            }
        }
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                int mid = up[v][j - 1];
                up[v][j] = mid == 0 ? 0 : up[mid][j - 1];
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int a = in.nextInt(), b = in.nextInt();
            sb.append(lca(up, depth, LOG, a, b)).append('\n');
        }
        System.out.print(sb);
    }

    static int lca(int[][] up, int[] depth, int LOG, int a, int b) {
        if (depth[a] < depth[b]) { int t = a; a = b; b = t; }
        int diff = depth[a] - depth[b];
        for (int j = LOG - 1; j >= 0; j--) {
            if ((diff & (1 << j)) != 0) a = up[a][j];
        }
        if (a == b) return a;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[a][j] != up[b][j]) {
                a = up[a][j];
                b = up[b][j];
            }
        }
        return up[a][0];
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
