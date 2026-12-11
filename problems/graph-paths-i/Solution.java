import java.io.*;
import java.util.*;

/** Reference solution: Graph Paths I (CSES 1723). Vector times matrix powers (binary exponentiation). */
public class Main {
    static final long MOD = 1_000_000_007L;
    static int n;

    static long[][] mul(long[][] a, long[][] b) {
        long[][] c = new long[n][n];
        for (int i = 0; i < n; i++)
            for (int t = 0; t < n; t++) {
                long v = a[i][t];
                if (v == 0) continue;
                long[] bt = b[t], ci = c[i];
                for (int j = 0; j < n; j++) ci[j] = (ci[j] + v * bt[j]) % MOD;
            }
        return c;
    }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        int m = nextInt(), k = nextInt();
        long[][] a = new long[n][n];
        for (int i = 0; i < m; i++) { int x = nextInt() - 1, y = nextInt() - 1; a[x][y]++; }
        long[][] row = new long[n][n]; // only row 0 is used: the distribution of walks from node 1
        row[0][0] = 1;
        while (k > 0) {
            if ((k & 1) == 1) row = mul(row, a);
            a = mul(a, a);
            k >>= 1;
        }
        System.out.println(row[0][n - 1]);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
