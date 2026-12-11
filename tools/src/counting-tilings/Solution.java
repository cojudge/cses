/** Reference solution: Counting Tilings (CSES 2181). Broken-profile DP, cell by cell. */
import java.io.*;

public class Main {
    static final int MOD = 1_000_000_007;

    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt();
        int full = 1 << n;
        int[] dp = new int[full], nd = new int[full];
        dp[0] = 1;
        // bit r of the mask: cell (r, current column) is already covered from the left
        for (int c = 0; c < m; c++) {
            for (int r = 0; r < n; r++) {
                java.util.Arrays.fill(nd, 0);
                for (int mask = 0; mask < full; mask++) {
                    int v = dp[mask];
                    if (v == 0) continue;
                    int bit = 1 << r;
                    if ((mask & bit) != 0) { // covered: next column cell r is free
                        int t = mask ^ bit; nd[t] = (nd[t] + v) % MOD;
                    } else {
                        // horizontal domino: covers next column's cell r
                        int t = mask | bit; nd[t] = (nd[t] + v) % MOD;
                        // vertical domino with cell r+1 (must be free in this column)
                        if (r + 1 < n && (mask & (bit << 1)) == 0) {
                            int t2 = mask | (bit << 1); // mark r+1 as covered in this column...
                            // r+1 is consumed now; when we visit r+1 it will see the bit and clear it
                            nd[t2] = (nd[t2] + v) % MOD;
                        }
                    }
                }
                int[] tmp = dp; dp = nd; nd = tmp;
            }
        }
        System.out.println(dp[0]);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
