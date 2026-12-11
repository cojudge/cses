import java.io.*;

/**
 * Reference solution: Beautiful Permutation II (CSES 3175).
 *
 * Greedy choice of the smallest unused number not differing by 1 from
 * the previous one (maintained with a disjoint-set "next free" array)
 * succeeds except for a constant-size adjustment at the very end,
 * depending on n modulo 5. There is no beautiful permutation for
 * n = 2 or n = 3.
 */
public class Main {
    static int find(int[] parent, int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        if (n == 2 || n == 3) {
            System.out.println("NO SOLUTION");
            return;
        }

        int[] parent = new int[n + 2];
        for (int i = 1; i <= n + 1; i++) parent[i] = i;
        boolean[] used = new boolean[n + 1];
        int[] path = new int[n];
        int len = 0;
        int prev = 0;
        while (len < n) {
            int cand = find(parent, 1);
            while (cand <= n && len > 0 && Math.abs(cand - prev) == 1) {
                cand = find(parent, cand + 1);
            }
            if (cand > n) break;
            path[len++] = cand;
            used[cand] = true;
            prev = cand;
            parent[cand] = find(parent, cand + 1);
        }

        if (len < n) {
            // Greedy is stuck with at most two values left, both
            // adjacent to the last chosen one. Repair the tail
            // according to n modulo 5.
            int[] rem = new int[n - len];
            int r = 0;
            for (int v = 1; v <= n; v++) {
                if (!used[v]) rem[r++] = v;
            }
            if (n % 5 == 2) {
                int a = path[len - 2], b = path[len - 1];
                path[len - 2] = b;
                path[len - 1] = a;
                path[len++] = rem[0];
            } else if (n % 5 == 3) {
                int a = path[len - 3], b = path[len - 2], c = path[len - 1];
                path[len - 3] = b;
                path[len - 2] = c;
                path[len - 1] = a;
                path[len++] = rem[0];
            } else if (n % 5 == 4) {
                int a = path[len - 2], b = path[len - 1];
                path[len - 2] = rem[0];
                path[len - 1] = rem[1];
                path[len++] = a;
                path[len++] = b;
            } else {
                throw new IllegalStateException("unexpected stuck case for n=" + n);
            }
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(' ');
            out.append(path[i]);
        }
        System.out.println(out);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
