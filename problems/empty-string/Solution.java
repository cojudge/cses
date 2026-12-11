import java.io.*;

/** Reference solution: Empty String (CSES 1080). */
public class Main {
    static final long MOD = 1000000007L;

    public static void main(String[] args) throws IOException {
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) s = s.split("\\s+")[0];
        int n = s.length();
        if (n == 0) {
            System.out.println(1);
            return;
        }

        // Binomial coefficients up to n (Pascal's rule), for interleavings.
        long[][] binom = new long[n + 1][n + 1];
        for (int i = 0; i <= n; i++) {
            binom[i][0] = binom[i][i] = 1;
            for (int j = 1; j < i; j++) {
                binom[i][j] = (binom[i - 1][j - 1] + binom[i - 1][j]) % MOD;
            }
        }

        // dp[l][r] = number of deletion sequences emptying s[l..r].
        // The character at l is deleted together with some equal partner
        // k (at odd distance). The inside (l+1..k-1) must be emptied
        // before that deletion; the outside (k+1..r) may be interleaved
        // arbitrarily with the inside deletions and the pair deletion:
        // choose which of the A+B+1 deletion slots the B outside
        // deletions occupy, where A and B are the numbers of deletions
        // inside and outside.
        long[][] dp = new long[n][n];
        for (int len = 2; len <= n; len += 2) {
            for (int l = 0; l + len - 1 < n; l++) {
                int r = l + len - 1;
                long total = 0;
                for (int k = l + 1; k <= r; k += 2) {
                    if (s.charAt(k) != s.charAt(l)) continue;
                    long inside = (l + 1 <= k - 1) ? dp[l + 1][k - 1] : 1;
                    if (inside == 0) continue;
                    long outside = (k + 1 <= r) ? dp[k + 1][r] : 1;
                    if (outside == 0) continue;
                    int a = (k - l - 1) / 2;
                    int b = (r - k) / 2;
                    total = (total + inside * outside % MOD * binom[a + b + 1][b]) % MOD;
                }
                dp[l][r] = total;
            }
        }
        System.out.println(dp[0][n - 1]);
    }
}
