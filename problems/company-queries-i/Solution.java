import java.io.*;
import java.util.*;

/** Reference solution: Company Queries I (CSES 1687). Binary lifting. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        List<Integer>[] children = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) children[i] = new ArrayList<>();
        int[] parent = new int[n + 1];
        for (int employee = 2; employee <= n; employee++) {
            int boss = in.nextInt();
            parent[employee] = boss;
            children[boss].add(employee);
        }

        int LOG = 1;
        while ((1 << LOG) <= n) LOG++;
        // up[v][j] = the ancestor of v that is 2^j levels higher (0 = none).
        int[][] up = new int[n + 1][LOG];
        for (int v = 1; v <= n; v++) up[v][0] = parent[v];
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                int mid = up[v][j - 1];
                up[v][j] = mid == 0 ? 0 : up[mid][j - 1];
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int node = in.nextInt();
            int k = in.nextInt();
            for (int j = 0; k > 0 && node != 0; j++) {
                if ((k & 1) == 1) node = up[node][j];
                k >>= 1;
            }
            sb.append(node == 0 ? -1 : node).append('\n');
        }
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
