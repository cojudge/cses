import java.io.*;
import java.util.*;

/** Reference solution: Convex Hull (CSES 2195). Monotone chain, keeps collinear edge points. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long[][] pts = new long[n][2];
        for (int i = 0; i < n; i++) {
            pts[i][0] = in.nextLong();
            pts[i][1] = in.nextLong();
        }
        Arrays.sort(pts, (a, b) -> a[0] != b[0] ? Long.compare(a[0], b[0]) : Long.compare(a[1], b[1]));

        // Lower and upper chains. Only strict right turns (cross < 0) are
        // popped, so points collinear along a hull edge are retained.
        List<long[]> lower = new ArrayList<>();
        for (long[] p : pts) {
            while (lower.size() >= 2
                    && cross(lower.get(lower.size() - 2), lower.get(lower.size() - 1), p) < 0) {
                lower.remove(lower.size() - 1);
            }
            lower.add(p);
        }
        List<long[]> upper = new ArrayList<>();
        for (int i = pts.length - 1; i >= 0; i--) {
            long[] p = pts[i];
            while (upper.size() >= 2
                    && cross(upper.get(upper.size() - 2), upper.get(upper.size() - 1), p) < 0) {
                upper.remove(upper.size() - 1);
            }
            upper.add(p);
        }

        // Concatenate the chains, dropping the duplicated endpoints.
        List<long[]> hull = new ArrayList<>();
        hull.addAll(lower.subList(0, lower.size() - 1));
        hull.addAll(upper.subList(0, upper.size() - 1));

        StringBuilder sb = new StringBuilder();
        sb.append(hull.size()).append('\n');
        for (long[] p : hull) {
            sb.append(p[0]).append(' ').append(p[1]).append('\n');
        }
        System.out.print(sb);
    }

    // Cross product (a - o) x (b - o). Differences reach 2 * 10^9, the
    // products 4 * 10^18, and their difference stays within a long.
    static long cross(long[] o, long[] a, long[] b) {
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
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
