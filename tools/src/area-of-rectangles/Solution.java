import java.io.*;
import java.util.*;

/** Reference solution: Area of Rectangles (CSES 1741). Sweep over x, segment tree with cover counts over compressed y. */
public class Main {
    static long[] ys;
    static int[] cover;
    static long[] len;
    static int m;

    static void update(int node, int lo, int hi, int l, int r, int v) { // elementary intervals [lo, hi)
        if (r <= lo || hi <= l) return;
        if (l <= lo && hi <= r) cover[node] += v;
        else {
            int mid = (lo + hi) >> 1;
            update(2 * node, lo, mid, l, r, v);
            update(2 * node + 1, mid, hi, l, r, v);
        }
        if (cover[node] > 0) len[node] = ys[hi] - ys[lo];
        else if (hi - lo == 1) len[node] = 0;
        else len[node] = len[2 * node] + len[2 * node + 1];
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int[] x1 = new int[n], y1 = new int[n], x2 = new int[n], y2 = new int[n];
        long[] all = new long[2 * n];
        for (int i = 0; i < n; i++) {
            x1[i] = nextInt(); y1[i] = nextInt(); x2[i] = nextInt(); y2[i] = nextInt();
            all[2 * i] = y1[i]; all[2 * i + 1] = y2[i];
        }
        Arrays.sort(all);
        int k = 0;
        for (int i = 0; i < 2 * n; i++) if (k == 0 || all[i] != all[k - 1]) all[k++] = all[i];
        ys = Arrays.copyOf(all, k);
        m = k - 1; // elementary intervals
        cover = new int[4 * Math.max(m, 1)];
        len = new long[4 * Math.max(m, 1)];
        // events: x, type(+1/-1), rect id
        long[] ev = new long[2 * n];
        for (int i = 0; i < n; i++) {
            ev[2 * i] = ((long) (x1[i] + 1_000_000) << 20 | 1L << 19 | i);     // +1 (ordering among equal x irrelevant)
            ev[2 * i + 1] = ((long) (x2[i] + 1_000_000) << 20 | i);           // -1
        }
        Arrays.sort(ev);
        long area = 0, prevX = 0;
        for (int e = 0; e < 2 * n; e++) {
            long x = (ev[e] >> 20) - 1_000_000;
            if (e > 0) area += len[1] * (x - prevX);
            int id = (int) (ev[e] & ((1 << 19) - 1));
            int v = ((ev[e] >> 19) & 1) == 1 ? 1 : -1;
            int l = Arrays.binarySearch(ys, y1[id]), r = Arrays.binarySearch(ys, y2[id]);
            if (m > 0) update(1, 0, m, l, r, v);
            prevX = x;
        }
        System.out.println(area);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    /** Reads a possibly negative integer. */
    static long nextLong() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
