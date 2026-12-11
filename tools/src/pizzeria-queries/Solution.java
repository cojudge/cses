import java.io.*;
import java.util.*;

/** Reference solution: Pizzeria Queries (CSES 2206). Two bottom-up min segment trees: p-i and p+i. */
public class Main {
    static int size;
    static long[] lo, hi; // lo: p[i] - i, hi: p[i] + i
    static final long INF = Long.MAX_VALUE / 4;

    static void set(int i, long p) {
        int v = size + i;
        lo[v] = p - i; hi[v] = p + i;
        for (v >>= 1; v >= 1; v >>= 1) { lo[v] = Math.min(lo[2 * v], lo[2 * v + 1]); hi[v] = Math.min(hi[2 * v], hi[2 * v + 1]); }
    }

    static long min(long[] t, int l, int r) { // [l, r)
        long res = INF;
        for (l += size, r += size; l < r; l >>= 1, r >>= 1) {
            if ((l & 1) == 1) res = Math.min(res, t[l++]);
            if ((r & 1) == 1) res = Math.min(res, t[--r]);
        }
        return res;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        size = 1;
        while (size < n + 1) size <<= 1;
        lo = new long[2 * size]; hi = new long[2 * size];
        Arrays.fill(lo, INF); Arrays.fill(hi, INF);
        for (int i = 1; i <= n; i++) set(i, nextInt());
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            if (nextInt() == 1) { int k = nextInt(); set(k, nextInt()); }
            else {
                int k = nextInt();
                long best = Math.min(min(lo, 1, k + 1) + k, min(hi, k, n + 1) - k);
                sb.append(best).append('\n');
            }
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
