import java.io.*;

/** Reference solution: Creating Strings II (CSES 1715). */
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
        // Read the whole input and take its first whitespace-separated token.
        byte[] all = System.in.readAllBytes();
        int start = 0;
        while (start < all.length && all[start] <= ' ') start++;
        int end = start;
        while (end < all.length && all[end] > ' ') end++;
        int n = end - start;

        int[] counts = new int[26];
        for (int i = start; i < end; i++) counts[all[i] - 'a']++;

        long[] fact = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[n + 1];
        invFact[n] = powMod(fact[n], MOD - 2);
        for (int i = n; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        long ans = fact[n];
        for (int c : counts) {
            if (c > 0) ans = ans * invFact[c] % MOD;
        }
        System.out.println(ans);
    }
}
