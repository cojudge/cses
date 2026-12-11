import java.io.*;

/** Reference solution: Tournament Graph Distribution (CSES 3232). Strongly connected counts + DP over the first component. */
public class Main {
    static final long MOD = 1_000_000_007L;

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[][] C = new long[n + 1][n + 1];
        for (int i = 0; i <= n; i++) { C[i][0] = 1; for (int j = 1; j <= i; j++) C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % MOD; }
        long[] T = new long[n + 1]; // all tournaments on m nodes
        for (int m = 0; m <= n; m++) {
            long e = (long) m * (m - 1) / 2, r = 1, b = 2;
            while (e > 0) { if ((e & 1) == 1) r = r * b % MOD; b = b * b % MOD; e >>= 1; }
            T[m] = r;
        }
        long[] S = new long[n + 1]; // strongly connected tournaments
        for (int m = 1; m <= n; m++) {
            long s = T[m];
            for (int i = 1; i < m; i++) s = (s - S[i] * C[m][i] % MOD * T[m - i]) % MOD;
            S[m] = (s + MOD) % MOD;
        }
        // D[m][k]: tournaments on m nodes with k components (top component chosen first)
        long[][] D = new long[n + 1][n + 1];
        D[0][0] = 1;
        for (int m = 1; m <= n; m++)
            for (int i = 1; i <= m; i++) {
                long f = C[m][i] * S[i] % MOD;
                if (f == 0) continue;
                long[] src = D[m - i], dst = D[m];
                for (int k = 1; k <= m - i + 1; k++) dst[k] = (dst[k] + f * src[k - 1]) % MOD;
            }
        StringBuilder sb = new StringBuilder();
        for (int k = 1; k <= n; k++) sb.append(D[n][k]).append('\n');
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
