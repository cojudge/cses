import java.io.*;

/** Reference solution: Divisor Analysis (CSES 2182). */
public class Main {
    static final long MOD = 1000000007L;
    static final long PHI = MOD - 1; // 1000000006

    static long powMod(long base, long exp, long mod) {
        long result = 1 % mod;
        base %= mod;
        while (exp > 0) {
            if ((exp & 1L) != 0) result = result * base % mod;
            base = base * base % mod;
            exp >>= 1;
        }
        return result;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        long[] p = new long[n];
        long[] e = new long[n];
        for (int i = 0; i < n; i++) {
            p[i] = nextLong(in);
            e[i] = nextLong(in);
        }

        long countMod = 1;    // D mod MOD
        long dModPhi = 1;     // D mod (MOD-1)
        long dModTwoPhi = 1;  // D mod 2*(MOD-1), needed to halve D modulo MOD-1
        boolean anyOddExponent = false;
        long sumMod = 1;
        for (int i = 0; i < n; i++) {
            long ep1 = e[i] + 1;
            countMod = countMod * (ep1 % MOD) % MOD;
            dModPhi = dModPhi * (ep1 % PHI) % PHI;
            dModTwoPhi = dModTwoPhi * (ep1 % (2 * PHI)) % (2 * PHI);
            if ((e[i] & 1L) != 0) anyOddExponent = true;
            // Geometric sum 1 + p + ... + p^e = (p^(e+1) - 1) / (p - 1).
            long term = (powMod(p[i], ep1, MOD) - 1 + MOD) % MOD;
            term = term * powMod(p[i] - 1, MOD - 2, MOD) % MOD;
            sumMod = sumMod * term % MOD;
        }

        // Product of all divisors: p_i appears with exponent e_i * D / 2.
        // p_i is coprime to MOD, so the exponent may be reduced modulo
        // MOD-1. When D is even, halve D modulo MOD-1 using its residue
        // modulo 2*(MOD-1); when D is odd every e_i is even, so halve e_i.
        long productMod = 1;
        if (anyOddExponent) {
            long halfD = dModTwoPhi / 2 % PHI;
            for (int i = 0; i < n; i++) {
                long expMod = (e[i] % PHI) * halfD % PHI;
                productMod = productMod * powMod(p[i], expMod, MOD) % MOD;
            }
        } else {
            for (int i = 0; i < n; i++) {
                long expMod = ((e[i] / 2) % PHI) * dModPhi % PHI;
                productMod = productMod * powMod(p[i], expMod, MOD) % MOD;
            }
        }
        System.out.println(countMod + " " + sumMod + " " + productMod);
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
