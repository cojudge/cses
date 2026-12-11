import java.io.*;
import java.util.*;

/** Reference solution: Point in Polygon (CSES 2192). Boundary + ray casting. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        long[] xs = new long[n];
        long[] ys = new long[n];
        for (int i = 0; i < n; i++) {
            xs[i] = in.nextLong();
            ys[i] = in.nextLong();
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < m; i++) {
            long px = in.nextLong(), py = in.nextLong();
            sb.append(classify(xs, ys, px, py)).append('\n');
        }
        System.out.print(sb);
    }

    static String classify(long[] xs, long[] ys, long px, long py) {
        int n = xs.length;
        boolean inside = false;
        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n;
            long ax = xs[i], ay = ys[i], bx = xs[j], by = ys[j];
            // Boundary: collinear with the edge and within its ranges.
            // Products reach 4 * 10^18, comfortably inside a long.
            long cross = (bx - ax) * (py - ay) - (by - ay) * (px - ax);
            if (cross == 0
                    && px >= Math.min(ax, bx) && px <= Math.max(ax, bx)
                    && py >= Math.min(ay, by) && py <= Math.max(ay, by)) {
                return "BOUNDARY";
            }
            // Ray casting to the right. The half-open y rule counts each
            // vertex once; the intersection abscissa is compared with px
            // by cross-multiplication (exact, no division).
            if ((ay > py) != (by > py)) {
                long dy = by - ay;
                long lhs = (px - ax) * dy;
                long rhs = (py - ay) * (bx - ax);
                boolean rayCrosses = dy > 0 ? lhs < rhs : lhs > rhs;
                if (rayCrosses) inside = !inside;
            }
        }
        return inside ? "INSIDE" : "OUTSIDE";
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
