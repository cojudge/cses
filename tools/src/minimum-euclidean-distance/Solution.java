import java.io.*;
import java.util.*;

/** Reference solution: Minimum Euclidean Distance (CSES 2194). Sweep by x with a y-ordered TreeSet. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[] x = new long[n], y = new long[n];
        Integer[] ord = new Integer[n];
        for (int i = 0; i < n; i++) { x[i] = nextLong(); y[i] = nextLong(); ord[i] = i; }
        Arrays.sort(ord, (a, b) -> Long.compare(x[a], x[b]));
        TreeSet<long[]> active = new TreeSet<>((a, b) -> a[0] != b[0] ? Long.compare(a[0], b[0]) : Long.compare(a[1], b[1]));
        long best = Long.MAX_VALUE;
        int left = 0;
        for (int k = 0; k < n; k++) {
            int i = ord[k];
            long d = best == Long.MAX_VALUE ? Long.MAX_VALUE : ceilSqrt(best);
            while (left < k && x[i] - x[ord[left]] > d) { int j = ord[left++]; active.remove(new long[]{y[j], j}); }
            long lo = d == Long.MAX_VALUE ? Long.MIN_VALUE : y[i] - d;
            for (long[] p : active.tailSet(new long[]{lo, Long.MIN_VALUE}, true)) {
                if (d != Long.MAX_VALUE && p[0] > y[i] + d) break;
                int j = (int) p[1];
                long dx = x[i] - x[j], dy = y[i] - y[j];
                long dist = dx * dx + dy * dy;
                if (dist < best) best = dist;
            }
            active.add(new long[]{y[i], i});
        }
        System.out.println(best);
    }

    static long ceilSqrt(long v) {
        long r = (long) Math.sqrt((double) v);
        while (r > 0 && r * r > v) r--;
        while (r * r < v) r++;
        return r;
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
