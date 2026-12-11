import java.io.*;
import java.util.Arrays;

/** Reference solution: Coding Company (CSES 1665). */
public class Main {
    static final int MOD = 1_000_000_007;

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int x = nextInt(in);
        int[] t = new int[n];
        for (int i = 0; i < n; i++) t[i] = nextInt(in);
        Arrays.sort(t);

        // Insert coders in increasing skill order. dp[open][penalty]
        // counts ways for the processed coders where "open" teams
        // have started (their lowest coder seen) but not yet ended
        // (their highest coder still to come). For the next coder
        // with skill s and gap g from the previous skill:
        //   1. start a new team here: open + 1, penalty unchanged;
        //   2. join one of the open teams: open unchanged;
        //   3. join one open team and close it now (this coder is its
        //      best): open - 1, penalty += g;
        //   4. form a singleton team: open, penalty unchanged.
        // Additionally, every step first adds open * g to the penalty
        // of all open teams. Only final states with open == 0 count.
        int[][] dp = new int[n + 1][x + 1];
        dp[0][0] = 1;
        for (int i = 0; i < n; i++) {
            int gap = (i == 0) ? 0 : t[i] - t[i - 1];
            int[][] ndp = new int[n + 1][x + 1];
            for (int open = 0; open <= i; open++) {
                for (int penalty = 0; penalty <= x; penalty++) {
                    int cur = dp[open][penalty];
                    if (cur == 0) continue;
                    int raised = penalty + open * gap;
                    if (raised > x) continue;
                    // Start a new team with this coder as its lowest.
                    ndp[open + 1][raised] = (ndp[open + 1][raised] + cur) % MOD;
                    // Join an existing open team (not its best, unless
                    // closed below).
                    ndp[open][raised] = (int) ((ndp[open][raised] + (long) open * cur) % MOD);
                    // Singleton team.
                    ndp[open][raised] = (ndp[open][raised] + cur) % MOD;
                    // Join an open team and close it with this coder
                    // as its best. The closing team still accrues the
                    // gap up to this coder, hence the raised penalty.
                    if (open > 0) {
                        ndp[open - 1][raised] = (int) ((ndp[open - 1][raised] + (long) open * cur) % MOD);
                    }
                }
            }
            dp = ndp;
        }
        System.out.println(sumRow(dp[0], x));
    }

    static int sumRow(int[] row, int x) {
        long s = 0;
        for (int v : row) {
            s += v;
            if (s >= MOD) s -= MOD;
        }
        return (int) (s % MOD);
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
