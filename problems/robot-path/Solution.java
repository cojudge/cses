import java.io.*;
import java.util.*;

/**
 * Reference solution: Robot Path (CSES 1742).
 * Binary search for the first command k whose prefix revisits a point; the prefix test detects an intersection
 * among axis-parallel segments in doubled coordinates (each earlier segment shortened by one half-unit at its end).
 * Then the exact stopping point on segment k is found by scanning the earlier segments.
 */
public class Main {
    static int n;
    static long[] px, py; // points P_0..P_n
    static int[] dx, dy;
    static long[] len;
    static final long OFF = 1L << 38;

    public static void main(String[] args) throws IOException {
        n = nextInt();
        px = new long[n + 1]; py = new long[n + 1]; dx = new int[n + 1]; dy = new int[n + 1]; len = new long[n + 1];
        for (int i = 1; i <= n; i++) {
            int c = nextChar(); long x = nextLong();
            dx[i] = c == 'R' ? 1 : c == 'L' ? -1 : 0;
            dy[i] = c == 'U' ? 1 : c == 'D' ? -1 : 0;
            len[i] = x;
            px[i] = px[i - 1] + dx[i] * x; py[i] = py[i - 1] + dy[i] * x;
        }
        int lo = 1, hi = n + 1; // smallest k with revisit, n+1 if none
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (intersects(mid)) hi = mid; else lo = mid + 1;
        }
        long total = 0;
        for (int i = 1; i < Math.min(lo, n + 1); i++) total += len[i];
        if (lo == n + 1) { System.out.println(total); return; }
        int k = lo;
        long best = Long.MAX_VALUE;
        long sx = px[k - 1], sy = py[k - 1];
        for (int j = 1; j < k; j++) {
            long ax = Math.min(px[j - 1], px[j]), bx = Math.max(px[j - 1], px[j]);
            long ay = Math.min(py[j - 1], py[j]), by = Math.max(py[j - 1], py[j]);
            // parameter t along segment k: point = S + t*d, t in [1, len[k]]
            long tLo, tHi;
            if (dx[k] != 0) { // moving horizontally: need y = sy in [ay, by]
                if (sy < ay || sy > by) continue;
                long t1 = (ax - sx) * dx[k], t2 = (bx - sx) * dx[k];
                tLo = Math.min(t1, t2); tHi = Math.max(t1, t2);
            } else {
                if (sx < ax || sx > bx) continue;
                long t1 = (ay - sy) * dy[k], t2 = (by - sy) * dy[k];
                tLo = Math.min(t1, t2); tHi = Math.max(t1, t2);
            }
            long t = Math.max(tLo, 1);
            if (t <= tHi && t <= len[k]) best = Math.min(best, t);
        }
        System.out.println(total + best);
    }

    /** Do the first k commands visit some point twice? */
    static boolean intersects(int k) {
        long[] x1 = new long[k], y1 = new long[k], x2 = new long[k], y2 = new long[k];
        for (int i = 1; i <= k; i++) {
            long ax = 2 * px[i - 1], ay = 2 * py[i - 1], bx = 2 * px[i], by = 2 * py[i];
            if (i < k) { bx -= dx[i]; by -= dy[i]; }
            x1[i - 1] = Math.min(ax, bx); x2[i - 1] = Math.max(ax, bx);
            y1[i - 1] = Math.min(ay, by); y2[i - 1] = Math.max(ay, by);
        }
        // collinear overlaps: after sorting by (line, start), any overlap shows up between neighbours
        int hc = 0, vc = 0;
        long[] hk = new long[k], vk = new long[k];
        for (int i = 0; i < k; i++) {
            if (y1[i] == y2[i]) hk[hc++] = i; else vk[vc++] = i;
        }
        Integer[] hs = new Integer[hc], vs = new Integer[vc];
        for (int i = 0; i < hc; i++) hs[i] = (int) hk[i];
        for (int i = 0; i < vc; i++) vs[i] = (int) vk[i];
        Arrays.sort(hs, (a, b) -> y1[a] != y1[b] ? Long.compare(y1[a], y1[b]) : Long.compare(x1[a], x1[b]));
        for (int i = 1; i < hc; i++) if (y1[hs[i]] == y1[hs[i - 1]] && x1[hs[i]] <= x2[hs[i - 1]]) return true;
        Arrays.sort(vs, (a, b) -> x1[a] != x1[b] ? Long.compare(x1[a], x1[b]) : Long.compare(y1[a], y1[b]));
        for (int i = 1; i < vc; i++) if (x1[vs[i]] == x1[vs[i - 1]] && y1[vs[i]] <= y2[vs[i - 1]]) return true;
        // horizontal-vertical crossings: sweep over x
        if (hc == 0 || vc == 0) return false;
        long[] ys = new long[hc];
        for (int i = 0; i < hc; i++) ys[i] = y1[hs[i]];
        Arrays.sort(ys);
        int u = 0;
        for (int i = 0; i < hc; i++) if (u == 0 || ys[i] != ys[u - 1]) ys[u++] = ys[i];
        long[] ev = new long[2 * hc + vc];
        int e = 0;
        for (int i = 0; i < hc; i++) {
            int id = hs[i];
            ev[e++] = ((x1[id] + OFF) * 4 + 0) << 17 | id;
            ev[e++] = ((x2[id] + OFF) * 4 + 2) << 17 | id;
        }
        for (int i = 0; i < vc; i++) { int id = vs[i]; ev[e++] = ((x1[id] + OFF) * 4 + 1) << 17 | id; }
        Arrays.sort(ev, 0, e);
        int[] bit = new int[u + 1];
        for (int t = 0; t < e; t++) {
            int id = (int) (ev[t] & ((1 << 17) - 1));
            int type = (int) ((ev[t] >> 17) & 3);
            if (type == 1) {
                int a = lowerBound(ys, u, y1[id]), b = lowerBound(ys, u, y2[id] + 1); // count ys in [y1, y2]
                int cnt = 0;
                for (int i = b; i > 0; i -= i & -i) cnt += bit[i];
                for (int i = a; i > 0; i -= i & -i) cnt -= bit[i];
                if (cnt > 0) return true;
            } else {
                int pos = lowerBound(ys, u, y1[id]) + 1, v = type == 0 ? 1 : -1;
                for (int i = pos; i <= u; i += i & -i) bit[i] += v;
            }
        }
        return false;
    }

    static int lowerBound(long[] a, int len, long v) {
        int lo = 0, hi = len;
        while (lo < hi) { int mid = (lo + hi) >>> 1; if (a[mid] < v) lo = mid + 1; else hi = mid; }
        return lo;
    }

    static int nextChar() throws IOException {
        int b = in.read();
        while (b < 'A' || b > 'Z') b = in.read();
        return b;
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
