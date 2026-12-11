import java.io.*;
import java.util.*;

/** Reference solution: Subarray Sum Constraints (CSES 3294). Weighted DSU on prefix sums. */
public class Main {
    static final class WeightedDSU {
        final int[] parent, sz;
        final long[] diff;

        WeightedDSU(int n) {
            parent = new int[n + 1];
            sz = new int[n + 1];
            diff = new long[n + 1];
            for (int i = 0; i <= n; i++) {
                parent[i] = i;
                sz[i] = 1;
            }
        }

        long[] find(int x) {
            if (parent[x] == x) return new long[]{x, 0};
            int p = parent[x];
            long[] res = find(p);
            diff[x] += res[1];
            parent[x] = (int) res[0];
            return new long[]{parent[x], diff[x]};
        }

        boolean uniteDiff(int a, int b, long w) {
            long[] ra = find(a);
            long[] rb = find(b);
            int rootA = (int) ra[0];
            int rootB = (int) rb[0];
            long da = ra[1], db = rb[1];
            if (rootA == rootB) return db - da == w;
            if (sz[rootA] < sz[rootB]) {
                parent[rootA] = rootB;
                diff[rootA] = db - da - w;
                sz[rootB] += sz[rootA];
            } else {
                parent[rootB] = rootA;
                diff[rootB] = da - db + w;
                sz[rootA] += sz[rootB];
            }
            return true;
        }

        long potential(int x) {
            return find(x)[1];
        }

        int rootOf(int x) {
            return (int) find(x)[0];
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        WeightedDSU dsu = new WeightedDSU(n);
        boolean ok = true;
        for (int i = 0; i < m; i++) {
            int l = in.nextInt();
            int r = in.nextInt();
            long s = in.nextLong();
            if (ok && !dsu.uniteDiff(l - 1, r, s)) ok = false;
        }
        if (!ok) {
            System.out.print("NO\n");
            return;
        }
        // Prefix variables p[0..n], p[0]=0 via component offsets chosen
        // greedily in index order (boundary x[i] set to 0 when a new
        // component first appears).
        HashMap<Integer, Long> compOffset = new HashMap<>();
        long[] pf = new long[n + 1];
        pf[0] = 0;
        compOffset.put(dsu.rootOf(0), -dsu.potential(0));
        for (int i = 1; i <= n; i++) {
            int ri = dsu.rootOf(i);
            long pi = dsu.potential(i);
            Long off = compOffset.get(ri);
            if (off == null) {
                off = pf[i - 1] - pi;
                compOffset.put(ri, off);
            }
            pf[i] = pi + off;
        }
        long LIM = 1000000000000000L;
        StringBuilder sb = new StringBuilder();
        sb.append("YES\n");
        for (int i = 1; i <= n; i++) {
            long xi = pf[i] - pf[i - 1];
            if (Math.abs(xi) > LIM) {
                System.out.print("NO\n");
                return;
            }
            if (i > 1) sb.append(' ');
            sb.append(xi);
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
