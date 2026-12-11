import java.io.*;
import java.util.*;

/** Reference solution: Houses and Schools (CSES 2087). Interval costs + divide-and-conquer DP. */
public class Main {
    static final long INF = 9100000000000000000L;
    static int n;
    static long[][] cost;
    static long[] dpPrev, dpCurr;
    static int layer;

    static void compute(int l, int r, int optL, int optR) {
        if (l > r) return;
        int mid = (l + r) >>> 1;
        long best = INF;
        int bestK = optR;
        int start = Math.max(optL, layer - 1);
        int end = Math.min(mid - 1, optR);
        for (int j = start; j <= end; j++) {
            if (dpPrev[j] == INF) continue;
            long val = dpPrev[j] + cost[j][mid - 1];
            if (val < best) {
                best = val;
                bestK = j;
            }
        }
        dpCurr[mid] = best;
        compute(l, mid - 1, optL, bestK);
        compute(mid + 1, r, bestK, optR);
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        n = in.nextInt();
        int k = in.nextInt();
        long[] c = new long[n];
        for (int i = 0; i < n; i++) c[i] = in.nextLong();
        if (k >= n) {
            System.out.print("0\n");
            return;
        }

        long[] prefW = new long[n + 1];
        long[] prefWC = new long[n + 1];
        for (int i = 0; i < n; i++) {
            prefW[i + 1] = prefW[i] + c[i];
            prefWC[i + 1] = prefWC[i] + c[i] * i;
        }

        // cost[l][r]: minimum walking distance for houses l..r served by
        // one school, placed at a weighted median of the interval. As r
        // grows for fixed l, the median only moves right.
        cost = new long[n][n];
        for (int l = 0; l < n; l++) {
            int med = l;
            for (int r = l; r < n; r++) {
                long total = prefW[r + 1] - prefW[l];
                long need = (total + 1) / 2;
                while (prefW[med + 1] - prefW[l] < need) med++;
                long leftW = prefW[med] - prefW[l];
                long leftWC = prefWC[med] - prefWC[l];
                long rightW = prefW[r + 1] - prefW[med + 1];
                long rightWC = prefWC[r + 1] - prefWC[med + 1];
                cost[l][r] = (long) med * leftW - leftWC + rightWC - (long) med * rightW;
            }
        }

        dpPrev = new long[n + 1];
        dpCurr = new long[n + 1];
        Arrays.fill(dpPrev, INF);
        dpPrev[0] = 0;
        for (layer = 1; layer <= k; layer++) {
            Arrays.fill(dpCurr, INF);
            compute(layer, n, layer - 1, n - 1);
            long[] tmp = dpPrev;
            dpPrev = dpCurr;
            dpCurr = tmp;
        }
        System.out.print(dpPrev[n] + "\n");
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
