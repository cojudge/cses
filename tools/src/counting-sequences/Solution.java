import java.io.*;

/** Reference solution: Counting Sequences (CSES 2228). */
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
        int k = nextInt(in);

        long[] fact = new long[k + 1];
        fact[0] = 1;
        for (int i = 1; i <= k; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[k + 1];
        invFact[k] = powMod(fact[k], MOD - 2);
        for (int i = k; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        // Inclusion-exclusion over the set of values absent from the
        // sequence: forcing j specific values to be absent leaves
        // (k-j)^n sequences, with sign (-1)^j and C(k, j) choices.
        long answer = 0;
        for (int j = 0; j <= k; j++) {
            long choose = fact[k] * invFact[j] % MOD * invFact[k - j] % MOD;
            long term = choose * powMod(k - j, n) % MOD;
            if ((j & 1) == 0) answer += term;
            else answer -= term;
            answer %= MOD;
        }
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
