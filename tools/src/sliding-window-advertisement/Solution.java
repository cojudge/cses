import java.io.*;
import java.util.*;

/**
 * Reference solution: Sliding Window Advertisement (CSES 3227).
 * Board i is the lowest on [l, r]. In the window starting at s its best width is
 * min(r, s+k-1) - max(l, s) + 1, linear in s on at most three pieces. Insert h*width
 * as line segments into a Li Chao tree over s and query every s.
 */
public class Main {
    static int W;
    static long[] lm, lb;
    static boolean[] has;

    static long eval(long m, long b, int s) { return m * s + b; }

    static void insertLine(int node, int nl, int nr, long m, long b) {
        while (true) {
            if (!has[node]) { has[node] = true; lm[node] = m; lb[node] = b; return; }
            int mid = (nl + nr) >> 1;
            boolean leftBetter = eval(m, b, nl) > eval(lm[node], lb[node], nl);
            boolean midBetter = eval(m, b, mid) > eval(lm[node], lb[node], mid);
            if (midBetter) { long t = lm[node]; lm[node] = m; m = t; t = lb[node]; lb[node] = b; b = t; }
            if (nl == nr) return;
            if (leftBetter != midBetter) { node = 2 * node; nr = mid; }
            else { node = 2 * node + 1; nl = mid + 1; }
        }
    }

    static void insertSegment(int node, int nl, int nr, int ql, int qr, long m, long b) {
        if (qr < nl || nr < ql) return;
        if (ql <= nl && nr <= qr) { insertLine(node, nl, nr, m, b); return; }
        int mid = (nl + nr) >> 1;
        insertSegment(2 * node, nl, mid, ql, qr, m, b);
        insertSegment(2 * node + 1, mid + 1, nr, ql, qr, m, b);
    }

    static long query(int s) {
        int node = 1, nl = 0, nr = W - 1;
        long best = 0;
        while (true) {
            if (has[node]) best = Math.max(best, eval(lm[node], lb[node], s));
            if (nl == nr) return best;
            int mid = (nl + nr) >> 1;
            if (s <= mid) { node = 2 * node; nr = mid; } else { node = 2 * node + 1; nl = mid + 1; }
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        long[] h = new long[n];
        for (int i = 0; i < n; i++) h[i] = nextInt(in);
        int[] L = new int[n], R = new int[n], st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) { while (top > 0 && h[st[top - 1]] >= h[i]) top--; L[i] = top == 0 ? 0 : st[top - 1] + 1; st[top++] = i; }
        top = 0;
        for (int i = n - 1; i >= 0; i--) { while (top > 0 && h[st[top - 1]] >= h[i]) top--; R[i] = top == 0 ? n - 1 : st[top - 1] - 1; st[top++] = i; }
        W = n - k + 1;
        lm = new long[4 * W]; lb = new long[4 * W]; has = new boolean[4 * W];
        for (int i = 0; i < n; i++) {
            int lo = Math.max(0, i - k + 1), hi = Math.min(i, W - 1);
            int l = L[i], r = R[i];
            // cut points where clipping starts/stops: left clipped iff s > l, right clipped iff s < r-k+1
            int[] cuts = {lo, l + 1, r - k + 1, hi + 1};
            Arrays.sort(cuts, 1, 3);
            for (int c = 0; c < 3; c++) {
                int p = Math.max(lo, cuts[c]), q = Math.min(hi, cuts[c + 1] - 1);
                if (c == 0) p = lo;
                if (p > q) continue;
                boolean lc = p > l, rc = p < r - k + 1;
                long slope = (rc ? 1 : 0) - (lc ? 1 : 0);
                long cons = (rc ? k - 1 : r) - (lc ? 0 : l) + 1;
                insertSegment(1, 0, W - 1, p, q, h[i] * slope, h[i] * cons);
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int s = 0; s < W; s++) sb.append(query(s)).append(s == W - 1 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
