import java.io.*;
import java.util.*;

/** Reference solution: Monster Game II (CSES 2085). DP + Li Chao tree. */
public class Main {
    static final long INF = (long) 4e18;
    static long[] segM, segB;
    static int[] xs;

    static long evalNode(int node, long x) {
        return segM[node] * x + segB[node];
    }

    static long evalLine(long m, long b, long x) {
        return m * x + b;
    }

    // Insert line y = m * X + b over compressed-coordinate range [l, r].
    static void addLine(long m, long b, int node, int l, int r) {
        int mid = (l + r) >>> 1;
        long curM = segM[node], curB = segB[node];
        if (evalLine(m, b, xs[mid]) < evalLine(curM, curB, xs[mid])) {
            long tm = curM, tb = curB;
            curM = m;
            curB = b;
            m = tm;
            b = tb;
        }
        segM[node] = curM;
        segB[node] = curB;
        if (l == r) return;
        if (evalLine(m, b, xs[l]) < evalLine(curM, curB, xs[l])) {
            addLine(m, b, node * 2, l, mid);
        } else if (evalLine(m, b, xs[r]) < evalLine(curM, curB, xs[r])) {
            addLine(m, b, node * 2 + 1, mid + 1, r);
        }
    }

    static long query(int idx) {
        long res = INF;
        int node = 1, l = 0, r = xs.length - 1;
        while (true) {
            res = Math.min(res, evalNode(node, xs[idx]));
            if (l == r) break;
            int mid = (l + r) >>> 1;
            if (idx <= mid) {
                node = node * 2;
                r = mid;
            } else {
                node = node * 2 + 1;
                l = mid + 1;
            }
        }
        return res;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long x0 = in.nextLong();
        long[] s = new long[n];
        long[] f = new long[n];
        for (int i = 0; i < n; i++) s[i] = in.nextLong();
        for (int i = 0; i < n; i++) f[i] = in.nextLong();

        // Coordinate-compress the query points (the strengths).
        long[] sorted = s.clone();
        Arrays.sort(sorted);
        int uniq = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || sorted[i] != sorted[i - 1]) sorted[uniq++] = sorted[i];
        }
        xs = new int[uniq];
        int[] compIdx = new int[n];
        for (int i = 0; i < n; i++) {
            compIdx[i] = Arrays.binarySearch(sorted, 0, uniq, s[i]);
            xs[compIdx[i]] = (int) s[i];
        }

        segM = new long[4 * uniq + 4];
        segB = new long[4 * uniq + 4];
        Arrays.fill(segB, INF);

        addLine(x0, 0, 1, 0, uniq - 1);  // escaping everything so far
        long answer = 0;
        for (int i = 0; i < n; i++) {
            // best[i] = min over previous kills j (and the initial skill)
            // of best[j] + s[i] * f[j]: a line per j evaluated at s[i].
            long best = query(compIdx[i]);
            if (i == n - 1) {
                answer = best;
            } else {
                addLine(f[i], best, 1, 0, uniq - 1);
            }
        }
        System.out.print(answer + "\n");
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
