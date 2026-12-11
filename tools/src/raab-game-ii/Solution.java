import java.io.*;

/**
 * Reference solution: Raab Game II (CSES 3400).
 *
 * A game is a turn ordering times a matching between the players'
 * cards, i.e. a permutation sigma of 1..n (the second player's card
 * matched to the first player's card i) together with an ordering of
 * the n turns. If sigma has a excedances (sigma[i] &lt; i), b
 * deficiencies (sigma[i] &gt; i) and c = n-a-b fixed points, the game
 * has scores a and b. The number of such sigma is C(n, c) times the
 * number D(a+b, a) of derangements with a excedances, computed by
 * inclusion-exclusion over forced fixed points from Eulerian numbers
 * E(k, a) (permutations of k with a excedances), which are built row
 * by row and accumulated into the queries on the fly.
 */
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
        int t = nextInt(in);
        int[] ns = new int[t];
        int[] as = new int[t];
        int[] bs = new int[t];
        int maxN = 0;
        int maxM = 0;
        for (int i = 0; i < t; i++) {
            ns[i] = nextInt(in);
            as[i] = nextInt(in);
            bs[i] = nextInt(in);
            maxN = Math.max(maxN, ns[i]);
            if (as[i] + bs[i] <= ns[i]) maxM = Math.max(maxM, as[i] + bs[i]);
        }

        long[] fact = new long[maxN + 1];
        fact[0] = 1;
        for (int i = 1; i <= maxN; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[maxN + 1];
        invFact[maxN] = powMod(fact[maxN], MOD - 2);
        for (int i = maxN; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        // deranged[i] accumulates D(m, a) for query i:
        //   D(m, a) = sum_k (-1)^(m-k) C(m, k) E(k, a).
        long[] deranged = new long[t];
        boolean[] valid = new boolean[t];
        for (int i = 0; i < t; i++) valid[i] = as[i] + bs[i] <= ns[i];

        // Eulerian row for current k: row[a] = E(k, a).
        long[] row = new long[maxM + 1];
        row[0] = 1;
        for (int k = 0; k <= maxM; k++) {
            for (int i = 0; i < t; i++) {
                if (!valid[i]) continue;
                int m = as[i] + bs[i];
                if (k > m || as[i] > k) continue;
                if (row[as[i]] == 0) continue;
                long choose = fact[m] * invFact[k] % MOD * invFact[m - k] % MOD;
                long term = choose * row[as[i]] % MOD;
                if ((m - k) % 2 == 0) deranged[i] += term;
                else deranged[i] -= term;
                deranged[i] %= MOD;
            }
            if (k == maxM) break;
            // Build E(k+1, *) from E(k, *):
            // E(n, a) = (n-a) E(n-1, a-1) + (a+1) E(n-1, a), n = k+1.
            int n = k + 1;
            long[] next = new long[maxM + 1];
            for (int a = 0; a < n; a++) {
                long value = (a + 1L) * row[a];
                if (a > 0) value += (n - a) * row[a - 1];
                next[a] = value % MOD;
            }
            row = next;
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < t; i++) {
            if (!valid[i]) {
                out.append("0\n");
                continue;
            }
            int n = ns[i];
            int c = n - as[i] - bs[i];
            long chooseDraws = fact[n] * invFact[c] % MOD * invFact[n - c] % MOD;
            long d = deranged[i] % MOD;
            if (d < 0) d += MOD;
            long answer = fact[n] * chooseDraws % MOD * d % MOD;
            out.append(answer).append('\n');
        }
        System.out.print(out);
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
