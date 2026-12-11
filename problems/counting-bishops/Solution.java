import java.io.*;
import java.util.Arrays;

/** Reference solution: Counting Bishops (CSES 2176). */
public class Main {
    static final long MOD = 1000000007L;

    // Rook-placement polynomial for rows whose column sets are nested
    // intervals: process widths in increasing order; a row of width a
    // extends a placement of t-1 bishops in a-(t-1) ways.
    static long[] colourPoly(int[] widths, int k) {
        Arrays.sort(widths);
        long[] dp = new long[Math.min(k, widths.length) + 1];
        dp[0] = 1;
        int placedLimit = 0;
        for (int a : widths) {
            int upper = Math.min(placedLimit + 1, k);
            for (int t = upper; t >= 1; t--) {
                int ways = a - (t - 1);
                if (ways > 0) {
                    dp[t] = (dp[t] + dp[t - 1] * ways) % MOD;
                }
            }
            placedLimit = upper;
        }
        return dp;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int k = nextInt(in);

        // Anti-diagonal lengths by colour. Bishops on black squares
        // never attack bishops on white squares, so the two colours
        // combine by convolution.
        int blackCount = (2 * n) / 2;
        int[] blackWidths = new int[blackCount];
        int idx = 0;
        for (int s = 0; s <= 2 * n - 2; s += 2) {
            blackWidths[idx++] = Math.min(s, 2 * n - 2 - s) + 1;
        }
        int whiteCount = (2 * n - 1) / 2;
        int[] whiteWidths = new int[whiteCount];
        idx = 0;
        for (int s = 1; s <= 2 * n - 2; s += 2) {
            whiteWidths[idx++] = Math.min(s, 2 * n - 2 - s) + 1;
        }

        long[] black = colourPoly(blackWidths, k);
        long[] white = colourPoly(whiteWidths, k);
        long answer = 0;
        for (int i = 0; i < black.length; i++) {
            int j = k - i;
            if (j >= 0 && j < white.length) {
                answer = (answer + black[i] * white[j]) % MOD;
            }
        }
        System.out.println(answer);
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
