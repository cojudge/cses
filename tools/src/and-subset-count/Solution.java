import java.io.*;

/** Reference solution: And Subset Count (CSES 3141). Superset sums, then Mobius inversion. */
public class Main {
    static final long MOD = 1_000_000_007L;

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int B = 1;
        while ((1 << B) <= n) B++;
        int S = 1 << B;
        int[] g = new int[S];
        for (int i = 0; i < n; i++) g[nextInt()]++;
        for (int b = 0; b < B; b++)
            for (int m = 0; m < S; m++)
                if ((m & (1 << b)) == 0) g[m] += g[m | (1 << b)];
        long[] pw = new long[n + 1];
        pw[0] = 1;
        for (int i = 1; i <= n; i++) pw[i] = pw[i - 1] * 2 % MOD;
        long[] f = new long[S];
        for (int m = 0; m < S; m++) f[m] = (pw[g[m]] - 1 + MOD) % MOD;
        for (int b = 0; b < B; b++)
            for (int m = 0; m < S; m++)
                if ((m & (1 << b)) == 0) f[m] = (f[m] - f[m | (1 << b)] + MOD) % MOD;
        StringBuilder sb = new StringBuilder();
        for (int k = 0; k <= n; k++) { if (k > 0) sb.append(' '); sb.append(f[k]); }
        System.out.println(sb);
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
