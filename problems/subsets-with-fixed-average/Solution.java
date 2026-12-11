import java.io.*;

/** Reference solution: Subsets with Fixed Average (CSES 3302). Subset-sum DP over shifted values. */
public class Main {
    static final int MOD = 1000000007;

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int a = in.nextInt();
        int[] x = new int[n];
        int maxAbs = 0;
        for (int i = 0; i < n; i++) {
            x[i] = in.nextInt();
            maxAbs += Math.abs(x[i] - a);
        }
        int W = 2 * maxAbs + 1;
        int OFF = maxAbs;
        int[] dp = new int[W];
        dp[OFF] = 1;
        for (int v : x) {
            int d = v - a;
            if (d >= 0) {
                for (int s = W - 1 - d; s >= 0; s--) {
                    int val = dp[s];
                    if (val != 0) {
                        int nv = dp[s + d] + val;
                        if (nv >= MOD) nv -= MOD;
                        dp[s + d] = nv;
                    }
                }
            } else {
                int ad = -d;
                for (int s = ad; s < W; s++) {
                    int val = dp[s];
                    if (val != 0) {
                        int nv = dp[s - ad] + val;
                        if (nv >= MOD) nv -= MOD;
                        dp[s - ad] = nv;
                    }
                }
            }
        }
        int ans = dp[OFF] - 1;
        if (ans < 0) ans += MOD;
        System.out.print(ans + "\n");
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
