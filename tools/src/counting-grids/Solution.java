import java.util.*;

/** Reference solution: Counting Grids (CSES 2210). Burnside over 4 rotations; exponents reduced mod p-1. */
public class Main {
    static final long MOD = 1_000_000_007L;

    static long pow2(long e) { // 2^e mod p, e may be ~10^18: reduce the exponent by Fermat
        e %= (MOD - 1);
        long r = 1, b = 2;
        while (e > 0) { if ((e & 1) == 1) r = r * b % MOD; b = b * b % MOD; e >>= 1; }
        return r;
    }

    public static void main(String[] args) {
        long n = new Scanner(System.in).nextLong();
        long cells = n * n;
        long quarter = (cells + 3) / 4, half = (cells + 1) / 2;
        long sum = (pow2(cells) + 2 * pow2(quarter) + pow2(half)) % MOD;
        long inv4 = (MOD + 1) / 4; // 4 * inv4 = MOD + 1 = 1 (mod MOD)
        System.out.println(sum * inv4 % MOD);
    }
}
