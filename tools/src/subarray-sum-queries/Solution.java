import java.io.*;
import java.util.*;

/** Reference solution: Subarray Sum Queries (CSES 1190). Bottom-up segment tree of (sum, pre, suf, best). */
public class Main {
    static int size;
    static long[] sum, pre, suf, best;

    static void leaf(int v, long x) { sum[v] = x; pre[v] = suf[v] = best[v] = Math.max(0, x); }

    static void pull(int v) {
        int l = 2 * v, r = l + 1;
        sum[v] = sum[l] + sum[r];
        pre[v] = Math.max(pre[l], sum[l] + pre[r]);
        suf[v] = Math.max(suf[r], sum[r] + suf[l]);
        best[v] = Math.max(Math.max(best[l], best[r]), suf[l] + pre[r]);
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt();
        size = 1;
        while (size < n) size <<= 1;
        sum = new long[2 * size]; pre = new long[2 * size]; suf = new long[2 * size]; best = new long[2 * size];
        for (int i = 0; i < n; i++) leaf(size + i, nextInt());
        for (int v = size - 1; v >= 1; v--) pull(v);
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < m; t++) {
            int v = size + nextInt() - 1;
            leaf(v, nextInt());
            for (v >>= 1; v >= 1; v >>= 1) pull(v);
            sb.append(best[1]).append('\n');
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
