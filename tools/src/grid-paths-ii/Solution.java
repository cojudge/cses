import java.io.*;
import java.util.Arrays;

/** Reference solution: Grid Paths II (CSES 1078). */
public class Main {
    static long[] fact, invFact;

    static long powMod(long base, long exp) {
        long result = 1;
        final long MOD = 1000000007L;
        base %= MOD;
        while (exp > 0) {
            if ((exp & 1L) != 0) result = result * base % MOD;
            base = base * base % MOD;
            exp >>= 1;
        }
        return result;
    }

    static long choose(int nn, int kk) {
        if (kk < 0 || kk > nn) return 0;
        return fact[nn] * invFact[kk] % 1000000007L * invFact[nn - kk] % 1000000007L;
    }

    static long pathsBetween(int y1, int x1, int y2, int x2) {
        int dy = y2 - y1;
        int dx = x2 - x1;
        if (dy < 0 || dx < 0) return 0;
        return choose(dx + dy, dy);
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        int[][] traps = new int[m][2];
        for (int i = 0; i < m; i++) {
            traps[i][0] = nextInt(in);
            traps[i][1] = nextInt(in);
        }
        Arrays.sort(traps, (p, q) -> {
            int sp = p[0] + p[1];
            int sq = q[0] + q[1];
            if (sp != sq) return Integer.compare(sp, sq);
            return Integer.compare(p[0], q[0]);
        });

        final long MOD = 1000000007L;
        fact = new long[2 * n + 1];
        fact[0] = 1;
        for (int i = 1; i <= 2 * n; i++) fact[i] = fact[i - 1] * i % MOD;
        invFact = new long[2 * n + 1];
        invFact[2 * n] = powMod(fact[2 * n], MOD - 2);
        for (int i = 2 * n; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        long[] dp = new long[m];
        for (int i = 0; i < m; i++) {
            long ways = pathsBetween(1, 1, traps[i][0], traps[i][1]);
            for (int j = 0; j < i; j++) {
                ways = (ways - dp[j] * pathsBetween(traps[j][0], traps[j][1],
                        traps[i][0], traps[i][1])) % MOD;
            }
            dp[i] = (ways % MOD + MOD) % MOD;
        }
        long answer = pathsBetween(1, 1, n, n);
        for (int j = 0; j < m; j++) {
            answer = (answer - dp[j] * pathsBetween(traps[j][0], traps[j][1], n, n)) % MOD;
        }
        answer %= MOD;
        if (answer < 0) answer += MOD;
        System.out.println(answer);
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
