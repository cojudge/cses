import java.io.*;
import java.util.*;

/** Reference solution: Graph Paths II (CSES 1724). (min,+) matrix power by repeated squaring. */
public class Main {
    static final long INF = Long.MAX_VALUE;
    static int n;

    static long[][] mul(long[][] a, long[][] b) {
        long[][] c = new long[n][n];
        for (long[] r : c) Arrays.fill(r, INF);
        for (int i = 0; i < n; i++)
            for (int t = 0; t < n; t++) {
                long v = a[i][t];
                if (v == INF) continue;
                long[] bt = b[t], ci = c[i];
                for (int j = 0; j < n; j++) if (bt[j] != INF && v + bt[j] < ci[j]) ci[j] = v + bt[j];
            }
        return c;
    }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        int m = nextInt(), k = nextInt();
        long[][] a = new long[n][n];
        for (long[] r : a) Arrays.fill(r, INF);
        for (int i = 0; i < m; i++) { int x = nextInt() - 1, y = nextInt() - 1; long c = nextInt(); a[x][y] = Math.min(a[x][y], c); }
        long[][] res = null; // null = identity (0 edges)
        while (k > 0) {
            if ((k & 1) == 1) res = res == null ? a : mul(res, a);
            k >>= 1;
            if (k > 0) a = mul(a, a);
        }
        System.out.println(res[0][n - 1] == INF ? -1 : res[0][n - 1]);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
