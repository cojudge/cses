import java.io.*;

/** Reference solution: Line Segment Intersection (CSES 2190). Exact orientations. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int t = in.nextInt();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < t; i++) {
            long x1 = in.nextLong(), y1 = in.nextLong();
            long x2 = in.nextLong(), y2 = in.nextLong();
            long x3 = in.nextLong(), y3 = in.nextLong();
            long x4 = in.nextLong(), y4 = in.nextLong();
            boolean hit = intersects(x1, y1, x2, y2, x3, y3, x4, y4);
            sb.append(hit ? "YES\n" : "NO\n");
        }
        System.out.print(sb);
    }

    // Sign of (b - a) x (c - a). Coordinate differences reach 2 * 10^9, so
    // each product reaches 4 * 10^18 and fits in a signed long.
    static int orient(long ax, long ay, long bx, long by, long cx, long cy) {
        long cross = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax);
        return Long.signum(cross);
    }

    static boolean onSegment(long ax, long ay, long px, long py, long bx, long by) {
        return px >= Math.min(ax, bx) && px <= Math.max(ax, bx)
                && py >= Math.min(ay, by) && py <= Math.max(ay, by);
    }

    static boolean intersects(long x1, long y1, long x2, long y2,
                              long x3, long y3, long x4, long y4) {
        int o1 = orient(x1, y1, x2, y2, x3, y3);
        int o2 = orient(x1, y1, x2, y2, x4, y4);
        int o3 = orient(x3, y3, x4, y4, x1, y1);
        int o4 = orient(x3, y3, x4, y4, x2, y2);
        if (o1 != o2 && o3 != o4) return true;
        // Collinear special cases: an endpoint on the other segment.
        if (o1 == 0 && onSegment(x1, y1, x3, y3, x2, y2)) return true;
        if (o2 == 0 && onSegment(x1, y1, x4, y4, x2, y2)) return true;
        if (o3 == 0 && onSegment(x3, y3, x1, y1, x4, y4)) return true;
        if (o4 == 0 && onSegment(x3, y3, x2, y2, x4, y4)) return true;
        return false;
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
