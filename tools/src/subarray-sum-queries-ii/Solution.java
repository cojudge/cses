import java.io.*;
import java.util.*;

/** Reference solution: Subarray Sum Queries II (CSES 3226). Bottom-up segment tree, ordered range merge. */
public class Main {
    static int size;
    static long[] sum, pre, suf, best;

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        size = 1;
        while (size < n) size <<= 1;
        sum = new long[2 * size]; pre = new long[2 * size]; suf = new long[2 * size]; best = new long[2 * size];
        for (int i = 0; i < n; i++) { int v = size + i; long x = nextInt(); sum[v] = x; pre[v] = suf[v] = best[v] = Math.max(0, x); }
        for (int v = size - 1; v >= 1; v--) {
            int l = 2 * v, r = l + 1;
            sum[v] = sum[l] + sum[r];
            pre[v] = Math.max(pre[l], sum[l] + pre[r]);
            suf[v] = Math.max(suf[r], sum[r] + suf[l]);
            best[v] = Math.max(Math.max(best[l], best[r]), suf[l] + pre[r]);
        }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int l = nextInt() - 1 + size, r = nextInt() + size;
            // left accumulator A (ranges taken from the left), right accumulator B (from the right)
            long as = 0, ap = 0, af = 0, ab = 0, bs = 0, bp = 0, bf = 0, bb = 0;
            while (l < r) {
                if ((l & 1) == 1) { // A = A + node l
                    long ns = as + sum[l], np = Math.max(ap, as + pre[l]), nf = Math.max(suf[l], sum[l] + af), nb = Math.max(Math.max(ab, best[l]), af + pre[l]);
                    as = ns; ap = np; af = nf; ab = nb; l++;
                }
                if ((r & 1) == 1) { // B = node r + B
                    r--;
                    long ns = sum[r] + bs, np = Math.max(pre[r], sum[r] + bp), nf = Math.max(bf, bs + suf[r]), nb = Math.max(Math.max(best[r], bb), suf[r] + bp);
                    bs = ns; bp = np; bf = nf; bb = nb;
                }
                l >>= 1; r >>= 1;
            }
            sb.append(Math.max(Math.max(ab, bb), af + bp)).append('\n');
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
