import java.io.*;
import java.util.HashMap;
import java.util.Map;

/** Reference solution: Distinct Values Splits (CSES 3190). */
public class Main {
    static final int MOD = 1_000_000_007;

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);

        // dp[i] = number of valid splits of the first i elements, and
        // pref[i] = dp[0] + ... + dp[i]. With L the smallest index
        // such that x[L..i] has distinct values, the last segment can
        // start at any of L..i, so dp[i] = sum of dp[L-1..i-1]. The
        // left border L only moves forward (sliding window).
        int[] pref = new int[n + 1];
        pref[0] = 1;
        Map<Integer, Integer> lastPos = new HashMap<>();
        int left = 1;
        int dpi = 0;
        for (int i = 1; i <= n; i++) {
            int x = nextInt(in);
            Integer prev = lastPos.get(x);
            if (prev != null && prev + 1 > left) left = prev + 1;
            lastPos.put(x, i);
            int value = pref[i - 1] - (left >= 2 ? pref[left - 2] : 0);
            dpi = value % MOD;
            if (dpi < 0) dpi += MOD;
            pref[i] = pref[i - 1] + dpi;
            if (pref[i] >= MOD) pref[i] -= MOD;
        }
        System.out.println(dpi);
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
