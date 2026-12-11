import java.io.*;
import java.util.*;

/** Reference solution: Nested Ranges Count (CSES 2169). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }
    static int[] bit;
    static void add(int i) { for (; i < bit.length; i += i & -i) bit[i]++; }
    static int sum(int i) { int s = 0; for (; i > 0; i -= i & -i) s += bit[i]; return s; }

    public static void main(String[] args) throws IOException {
        int n = ni();
        int[] x = new int[n], y = new int[n];
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) { x[i] = ni(); y[i] = ni(); idx[i] = i; }
        int[] ys = y.clone();
        Arrays.sort(ys);
        int[] rank = new int[n];                 // 1-based rank of each end (ends may repeat)
        for (int i = 0; i < n; i++) rank[i] = Arrays.binarySearch(ys, y[i]) + 1;
        // binarySearch may return any of equal values: normalise to the first occurrence
        for (int i = 0; i < n; i++) { int r = rank[i]; while (r > 1 && ys[r - 2] == y[i]) r--; rank[i] = r; }
        Arrays.sort(idx, (p, q) -> x[p] != x[q] ? Integer.compare(x[p], x[q]) : Integer.compare(y[q], y[p]));
        long[] contains = new long[n], contained = new long[n];
        bit = new int[n + 2];
        for (int t = n - 1; t >= 0; t--) {       // later ranges with end <= ours
            int i = idx[t];
            contains[i] = sum(rank[i] + cntEq(ys, y[i]) - 1);
            add(rank[i]);
        }
        bit = new int[n + 2];
        for (int t = 0; t < n; t++) {            // earlier ranges with end >= ours
            int i = idx[t];
            contained[i] = t - sum(rank[i] - 1);
            add(rank[i]);
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) sb.append(contains[i]).append(i + 1 < n ? ' ' : '\n');
        for (int i = 0; i < n; i++) sb.append(contained[i]).append(i + 1 < n ? ' ' : '\n');
        System.out.print(sb);
    }

    static int cntEq(int[] sorted, int v) {      // number of elements equal to v
        int lo = 0, hi = sorted.length;
        while (lo < hi) { int m = (lo + hi) >>> 1; if (sorted[m] < v) lo = m + 1; else hi = m; }
        int first = lo;
        hi = sorted.length;
        while (lo < hi) { int m = (lo + hi) >>> 1; if (sorted[m] <= v) lo = m + 1; else hi = m; }
        return lo - first;
    }
}
