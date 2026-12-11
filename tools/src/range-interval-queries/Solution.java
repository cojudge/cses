import java.io.*;
import java.util.*;

/** Reference solution: Range Interval Queries (CSES 3163). Merge sort tree with binary searches. */
public class Main {
    static int size;
    static int[][] node;

    static int countLE(int[] a, int v) { // number of elements <= v
        int lo = 0, hi = a.length;
        while (lo < hi) { int m = (lo + hi) >>> 1; if (a[m] <= v) lo = m + 1; else hi = m; }
        return lo;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        size = 1;
        while (size < n) size <<= 1;
        node = new int[2 * size][];
        for (int i = 0; i < size; i++) node[size + i] = i < n ? new int[]{nextInt()} : new int[0];
        for (int v = size - 1; v >= 1; v--) {
            int[] l = node[2 * v], r = node[2 * v + 1], m = new int[l.length + r.length];
            int i = 0, j = 0, k = 0;
            while (i < l.length || j < r.length) m[k++] = (j == r.length || (i < l.length && l[i] <= r[j])) ? l[i++] : r[j++];
            node[v] = m;
        }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int a = nextInt() - 1, b = nextInt(), c = nextInt(), d = nextInt();
            int res = 0;
            for (int l = a + size, r = b + size; l < r; l >>= 1, r >>= 1) {
                if ((l & 1) == 1) { res += countLE(node[l], d) - countLE(node[l], c - 1); l++; }
                if ((r & 1) == 1) { --r; res += countLE(node[r], d) - countLE(node[r], c - 1); }
            }
            sb.append(res).append('\n');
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
