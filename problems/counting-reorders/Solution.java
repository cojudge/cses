import java.io.*;
import java.util.Arrays;

/** Reference solution: Counting Reorders (CSES 2421). */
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
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) s = s.split("\\s+")[0];
        int n = s.length();

        int[] counts = new int[26];
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (ch >= 'a' && ch <= 'z') counts[ch - 'a']++;
            else if (ch >= 'A' && ch <= 'Z') counts[ch - 'A']++;
        }

        long[] fact = new long[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[n + 1];
        invFact[n] = powMod(fact[n], MOD - 2);
        for (int i = n; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        // Inclusion-exclusion over merges of equal letters. For a
        // letter occurring c times, gluing it into c-j blocks (j merges)
        // can be done in C(c-1, j) ways, and the blocks of all letters
        // (n-J blocks for J total merges) permute in (n-J)! / prod(c-j)!
        // ways. The DP accumulates prod C(c-1, j) / (c-j)! over letters
        // by the total merge count J.
        long[] dp = new long[n + 1];
        dp[0] = 1;
        int curMax = 0;
        for (int c : counts) {
            if (c == 0) continue;
            long[] next = new long[n + 1];
            for (int used = 0; used <= curMax; used++) {
                if (dp[used] == 0) continue;
                for (int j = 0; j < c; j++) {
                    long choose = fact[c - 1] * invFact[j] % MOD * invFact[c - 1 - j] % MOD;
                    long factor = choose * invFact[c - j] % MOD;
                    next[used + j] = (next[used + j] + dp[used] * factor) % MOD;
                }
            }
            dp = next;
            curMax += c - 1;
        }

        long answer = 0;
        for (int j = 0; j <= curMax; j++) {
            long term = dp[j] * fact[n - j] % MOD;
            if ((j & 1) == 0) answer += term;
            else answer -= term;
            answer %= MOD;
        }
        if (answer < 0) answer += MOD;
        System.out.println(answer);
    }
}
