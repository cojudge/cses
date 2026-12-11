import java.io.*;
import java.util.*;

/** Reference solution: Hamiltonian Flights (CSES 1690). Bitmask DP, pushing forward over outgoing flights. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        final int MOD = 1_000_000_007;
        int n = nextInt(in), m = nextInt(in);
        int[][] cnt = new int[n][n];
        for (int i = 0; i < m; i++) { int a = nextInt(in) - 1, b = nextInt(in) - 1; cnt[a][b]++; }
        int[][] outs = new int[n][];
        int[][] mult = new int[n][];
        for (int a = 0; a < n; a++) {
            int k = 0;
            for (int b = 0; b < n; b++) if (cnt[a][b] > 0 && b != 0) k++;
            outs[a] = new int[k]; mult[a] = new int[k];
            k = 0;
            for (int b = 0; b < n; b++) if (cnt[a][b] > 0 && b != 0) { outs[a][k] = b; mult[a][k++] = cnt[a][b]; }
        }
        int full = (1 << n) - 1, last = n - 1;
        int[] dp = new int[(1 << n) * n];
        dp[1 * n + 0] = 1;
        for (int mask = 1; mask <= full; mask += 2) { // masks containing city 1 (bit 0)
            if ((mask >> last & 1) != 0 && mask != full) continue;
            int base = mask * n;
            for (int v = 0; v < n; v++) {
                int ways = dp[base + v];
                if (ways == 0 || v == last) continue;
                int[] o = outs[v], mu = mult[v];
                for (int j = 0; j < o.length; j++) {
                    int u = o[j];
                    if ((mask >> u & 1) != 0) continue;
                    int nm = mask | (1 << u);
                    if (u == last && nm != full) continue;
                    int idx = nm * n + u;
                    dp[idx] = (int) ((dp[idx] + (long) ways * mu[j]) % MOD);
                }
            }
        }
        System.out.println(dp[full * n + last]);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
