import java.io.*;

/** Reference solution: Line Segments Trace II (CSES 3428). Li Chao tree with range insertion. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt();
        initTree(m + 1);
        for (int i = 0; i < n; i++) {
            int x1 = nextInt(); long y1 = nextLong(); int x2 = nextInt(); long y2 = nextLong();
            long s = (y2 - y1) / (x2 - x1);
            insertRange(1, 0, m, x1, x2, s, y1 - s * x1);
        }
        StringBuilder sb = new StringBuilder();
        for (int x = 0; x <= m; x++) {
            long v = query(0, m, x);
            if (x > 0) sb.append(' ');
            sb.append(v == Long.MIN_VALUE ? -1 : v);
        }
        System.out.println(sb);
    }

    // Li Chao tree for maximum over integer x in [0, SIZE); empty nodes hold no line.
    static long[] la, lb;
    static boolean[] has;

    static long val(int node, long x) { return la[node] * x + lb[node]; }

    static void insertLine(int node, int lo, int hi, long a, long b) {
        while (true) {
            if (!has[node]) { has[node] = true; la[node] = a; lb[node] = b; return; }
            int mid = (lo + hi) >>> 1;
            boolean leftBetter = a * lo + b > val(node, lo);
            boolean midBetter = a * mid + b > val(node, mid);
            if (midBetter) { long ta = la[node], tb = lb[node]; la[node] = a; lb[node] = b; a = ta; b = tb; }
            if (lo == hi) return;
            if (leftBetter != midBetter) { node = 2 * node; hi = mid; }
            else { node = 2 * node + 1; lo = mid + 1; }
        }
    }

    /** Inserts a line active only on [l, r]. */
    static void insertRange(int node, int lo, int hi, int l, int r, long a, long b) {
        if (r < lo || hi < l) return;
        if (l <= lo && hi <= r) { insertLine(node, lo, hi, a, b); return; }
        int mid = (lo + hi) >>> 1;
        insertRange(2 * node, lo, mid, l, r, a, b);
        insertRange(2 * node + 1, mid + 1, hi, l, r, a, b);
    }

    static long query(int lo, int hi, long x) {
        int node = 1;
        long best = Long.MIN_VALUE;
        while (true) {
            if (has[node]) best = Math.max(best, val(node, x));
            if (lo == hi) return best;
            int mid = (lo + hi) >>> 1;
            if (x <= mid) { node = 2 * node; hi = mid; } else { node = 2 * node + 1; lo = mid + 1; }
        }
    }

    static void initTree(int size) { la = new long[4 * size]; lb = new long[4 * size]; has = new boolean[4 * size]; }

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
