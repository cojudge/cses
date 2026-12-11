import java.io.*;

/** Reference solution: Grid Completion (CSES 2429). Inclusion-exclusion over squares that would get both letters. */
public class Main {
    static final long MOD = 1_000_000_007L;
    static long[] fact, inv;

    static long C(int a, int b) { return b < 0 || b > a ? 0 : fact[a] * inv[b] % MOD * inv[a - b] % MOD; }

    /** sum_y (-1)^y C(p, y) (m - y)! */
    static long fill(int m, int p) {
        long r = 0;
        for (int y = 0; y <= Math.min(p, m); y++) {
            long term = C(p, y) * fact[m - y] % MOD;
            r = (y % 2 == 0) ? (r + term) % MOD : (r - term + MOD) % MOD;
        }
        return r;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int n = Integer.parseInt(br.readLine().trim());
        char[][] g = new char[n][];
        for (int i = 0; i < n; i++) g[i] = br.readLine().trim().toCharArray();
        boolean[] rowA = new boolean[n], rowB = new boolean[n], colA = new boolean[n], colB = new boolean[n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
            if (g[i][j] == 'A') { rowA[i] = true; colA[j] = true; }
            if (g[i][j] == 'B') { rowB[i] = true; colB[j] = true; }
        }
        int freeA = 0, freeB = 0, r = 0, c = 0, pa = 0, pb = 0;
        for (int i = 0; i < n; i++) {
            if (!rowA[i]) freeA++;
            if (!rowB[i]) freeB++;
            if (!rowA[i] && !rowB[i]) r++;
            if (!colA[i] && !colB[i]) c++;
        }
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
            if (g[i][j] == 'A' && !rowB[i] && !colB[j]) pa++;
            if (g[i][j] == 'B' && !rowA[i] && !colA[j]) pb++;
        }
        fact = new long[n + 1]; inv = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
        long e = MOD - 2, b = fact[n], x = 1;
        while (e > 0) { if ((e & 1) == 1) x = x * b % MOD; b = b * b % MOD; e >>= 1; }
        inv[n] = x;
        for (int i = n; i > 0; i--) inv[i - 1] = inv[i] * i % MOD;
        long total = 0;
        for (int k = 0; k <= Math.min(r, c); k++) {
            long term = C(r, k) * C(c, k) % MOD * fact[k] % MOD * fill(freeA - k, pb) % MOD * fill(freeB - k, pa) % MOD;
            total = (k % 2 == 0) ? (total + term) % MOD : (total - term + MOD) % MOD;
        }
        System.out.println(total);
    }
}
