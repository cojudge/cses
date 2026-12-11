import java.io.*;

/** Reference solution: Bracket Sequences II (CSES 2187). */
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
        String content = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        String[] parts = content.split("\\s+");
        int n = Integer.parseInt(parts[0]);
        StringBuilder pref = new StringBuilder();
        if (parts.length > 1) {
            for (int i = 0; i < parts[1].length(); i++) {
                char ch = parts[1].charAt(i);
                if (ch == '(' || ch == ')') pref.append(ch);
            }
        }
        int bal = 0;
        for (int i = 0; i < pref.length(); i++) {
            bal += pref.charAt(i) == '(' ? 1 : -1;
            if (bal < 0) {
                System.out.println(0);
                return;
            }
        }
        int r = n - pref.length();
        if (r < bal || ((r - bal) & 1) != 0) {
            System.out.println(0);
            return;
        }
        int ups = (r - bal) / 2;

        long[] fact = new long[r + 1];
        fact[0] = 1;
        for (int i = 1; i <= r; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[r + 1];
        invFact[r] = powMod(fact[r], MOD - 2);
        for (int i = r; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        long total = choose(fact, invFact, r, ups);
        long bad = choose(fact, invFact, r, ups - 1);
        long ans = (total - bad) % MOD;
        if (ans < 0) ans += MOD;
        System.out.println(ans);
    }

    static long choose(long[] fact, long[] invFact, int n, int k) {
        if (k < 0 || k > n) return 0;
        return fact[n] * invFact[k] % MOD * invFact[n - k] % MOD;
    }

}
