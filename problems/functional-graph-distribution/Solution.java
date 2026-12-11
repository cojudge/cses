import java.io.*;

/** Reference solution: Functional Graph Distribution (CSES 2415). Sum over cycle-node counts j of c(j,k) * forests(n, j). */
public class Main {
    static final long MOD = 1_000_000_007L;

    static long power(long b, long e) {
        long r = 1; b %= MOD;
        while (e > 0) { if ((e & 1) == 1) r = r * b % MOD; b = b * b % MOD; e >>= 1; }
        return r;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[] fact = new long[n + 1], inv = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
        inv[n] = power(fact[n], MOD - 2);
        for (int i = n; i > 0; i--) inv[i - 1] = inv[i] * i % MOD;
        long[] ans = new long[n + 1];
        long[] st = new long[n + 1], ns = new long[n + 1]; // unsigned Stirling numbers of the first kind, row j
        st[0] = 1;
        for (int j = 1; j <= n; j++) {
            ns[0] = 0;
            for (int k = 1; k <= j; k++) ns[k] = (st[k - 1] + (long) (j - 1) * st[k]) % MOD;
            long[] t = st; st = ns; ns = t;
            if (j + 1 <= n) st[j + 1] = 0; // clear a stale entry from an older row
            // forests on n nodes with j given roots: C(n, j) * j * n^(n-j-1)  (1 when j == n)
            long forests = fact[n] * inv[j] % MOD * inv[n - j] % MOD;
            if (j < n) forests = forests * j % MOD * power(n, n - j - 1) % MOD;
            for (int k = 1; k <= j; k++) ans[k] = (ans[k] + st[k] * forests) % MOD;
        }
        StringBuilder sb = new StringBuilder();
        for (int k = 1; k <= n; k++) sb.append(ans[k]).append('\n');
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
