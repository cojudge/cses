import java.io.*;

/** Reference solution: Counting Permutations (CSES 1075). */
public class Main {
    static final long MOD = 1000000007L;

    static long powMod(long base, long exp) {
        long result = 1;
        base %= MOD;
        while (exp > 0) {
            if ((exp & 1L) != 0) result = result * base % MOD;
            base = base * base % MOD;
            exp >>= 1;
        }
        return result;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        if (n == 0) {
            System.out.println(1);
            return;
        }

        long[] fact = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[n + 1];
        invFact[n] = powMod(fact[n], MOD - 2);
        for (int i = n; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;
        long[] pow2 = new long[n + 1];
        pow2[0] = 1;
        for (int i = 1; i <= n; i++) pow2[i] = pow2[i - 1] * 2 % MOD;

        // Inclusion-exclusion over the set of adjacencies |i, i+1| forced
        // to appear as neighbours. Forcing k adjacencies that form t
        // blocks gives C(k-1, t-1) * C(n-k, t) such sets, each block can
        // be oriented in 2 ways, and the n-k blocks permute freely.
        long answer = 0;
        for (int k = 0; k < n; k++) {
            long ways;
            if (k == 0) {
                ways = 1;
            } else {
                ways = 0;
                int tMax = Math.min(k, n - k);
                for (int t = 1; t <= tMax; t++) {
                    long add = choose(fact, invFact, k - 1, t - 1)
                            * choose(fact, invFact, n - k, t) % MOD;
                    add = add * pow2[t] % MOD;
                    ways += add;
                    if (ways >= MOD) ways -= MOD;
                }
            }
            long term = fact[n - k] * ways % MOD;
            if ((k & 1) == 0) answer += term;
            else answer -= term;
            answer %= MOD;
        }
        if (answer < 0) answer += MOD;
        System.out.println(answer);
    }

    static long choose(long[] fact, long[] invFact, int n, int k) {
        if (k < 0 || k > n) return 0;
        return fact[n] * invFact[k] % MOD * invFact[n - k] % MOD;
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
