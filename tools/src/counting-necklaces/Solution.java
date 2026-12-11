import java.util.*;

/** Reference solution: Counting Necklaces (CSES 2209). Burnside: average of m^gcd(i, n) over all rotations. */
public class Main {
    static final long MOD = 1_000_000_007L;

    static long power(long b, long e) { long r = 1; b %= MOD; while (e > 0) { if ((e & 1) == 1) r = r * b % MOD; b = b * b % MOD; e >>= 1; } return r; }

    static int gcd(int a, int b) { while (b != 0) { int t = a % b; a = b; b = t; } return a; }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long m = sc.nextLong();
        long[] pw = new long[n + 1];
        pw[0] = 1;
        for (int i = 1; i <= n; i++) pw[i] = pw[i - 1] * m % MOD;
        long total = 0;
        for (int i = 0; i < n; i++) total += pw[gcd(i, n)]; // gcd(0, n) = n
        total %= MOD;
        System.out.println(total * power(n, MOD - 2) % MOD);
    }
}
