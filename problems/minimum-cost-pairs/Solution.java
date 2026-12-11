import java.io.*;
import java.util.Arrays;

/**
 * Reference solution: Minimum Cost Pairs (CSES 3402).
 *
 * After sorting, optimal pairs are neighbours. For an interval we
 * keep four concave arrays: F00 (free), F10 (first element unused),
 * F01 (last unused), F11 (both unused), indexed by pair count.
 * Combining two adjacent intervals uses min-plus convolution of
 * concave sequences (merge of sorted marginal gains) plus the
 * option of taking the crossing pair. A divide-and-conquer merge
 * over the sorted array yields F00 at the root in O(n log n).
 */
public class Main {
    static final long INF = (long) 4e18;
    static long[] a;
    static int n;

    // Node: four arrays [variant][k], variant order 00,10,01,11.
    static final class Seg {
        long[][] v;
        int len;
    }

    // Min-plus convolution of concave sequences via marginal merge.
    static long[] convConcave(long[] X, long[] Y) {
        int nx = X.length;
        int ny = Y.length;
        long[] dx = new long[Math.max(0, nx - 1)];
        long[] dy = new long[Math.max(0, ny - 1)];
        for (int i = 1; i < nx; i++) dx[i - 1] = X[i] - X[i - 1];
        for (int i = 1; i < ny; i++) dy[i - 1] = Y[i] - Y[i - 1];
        long[] out = new long[dx.length + dy.length + 1];
        long s = X[0] + Y[0];
        out[0] = s;
        int i = 0, j = 0, t = 1;
        while (i < dx.length && j < dy.length) {
            if (dx[i] <= dy[j]) s += dx[i++];
            else s += dy[j++];
            out[t++] = s;
        }
        while (i < dx.length) {
            s += dx[i++];
            out[t++] = s;
        }
        while (j < dy.length) {
            s += dy[j++];
            out[t++] = s;
        }
        return out;
    }

    static long[] shiftedConv(long[] X, long[] Y, long gap) {
        long[] c = convConcave(X, Y);
        long[] out = new long[c.length + 1];
        out[0] = INF;
        for (int i = 0; i < c.length; i++) out[i + 1] = c[i] + gap;
        return out;
    }

    static long[] pointwiseMin(long[] U, long[] V) {
        int len = Math.max(U.length, V.length);
        long[] out = new long[len];
        for (int i = 0; i < len; i++) {
            long u = i < U.length ? U[i] : INF;
            long v = i < V.length ? V[i] : INF;
            out[i] = Math.min(u, v);
        }
        return out;
    }

    static Seg combine(Seg A, Seg B, long gap) {
        Seg res = new Seg();
        res.len = A.len + B.len;
        res.v = new long[4][];
        res.v[0] = pointwiseMin(convConcave(A.v[0], B.v[0]), shiftedConv(A.v[2], B.v[1], gap));
        res.v[1] = pointwiseMin(convConcave(A.v[1], B.v[0]),
                A.len >= 2 ? shiftedConv(A.v[3], B.v[1], gap) : new long[] {INF});
        res.v[2] = pointwiseMin(convConcave(A.v[0], B.v[2]),
                B.len >= 2 ? shiftedConv(A.v[2], B.v[3], gap) : new long[] {INF});
        res.v[3] = pointwiseMin(convConcave(A.v[1], B.v[2]),
                (A.len >= 2 && B.len >= 2) ? shiftedConv(A.v[3], B.v[3], gap) : new long[] {INF});
        return res;
    }

    static Seg solveRec(int l, int r) {
        // elements a[l..r] inclusive
        Seg seg = new Seg();
        seg.len = r - l + 1;
        seg.v = new long[4][];
        if (seg.len == 1) {
            for (int t = 0; t < 4; t++) seg.v[t] = new long[] {0};
            return seg;
        }
        if (seg.len == 2) {
            seg.v[0] = new long[] {0, a[r] - a[l]};
            seg.v[1] = new long[] {0};
            seg.v[2] = new long[] {0};
            seg.v[3] = new long[] {0};
            return seg;
        }
        int mid = (l + r) >>> 1;
        Seg A = solveRec(l, mid);
        Seg B = solveRec(mid + 1, r);
        return combine(A, B, a[mid + 1] - a[mid]);
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        n = nextInt(in);
        a = new long[n];
        for (int i = 0; i < n; i++) a[i] = nextLong(in);
        Arrays.sort(a);

        Seg root = solveRec(0, n - 1);
        long[] F = root.v[0];
        StringBuilder out = new StringBuilder();
        for (int k = 1; k <= n / 2; k++) {
            if (k > 1) out.append(' ');
            out.append(F[k]);
        }
        System.out.println(out);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
