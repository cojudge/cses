import java.io.*;
import java.util.*;

/** Reference solution: Intersection Points (CSES 1740). Sweep over x with a Fenwick tree over y. */
public class Main {
    static final int OFF = 1_000_001, SIZE = 2_000_003;
    static int[] bit = new int[SIZE + 1];

    static void update(int i, int v) { for (i += OFF; i <= SIZE; i += i & -i) bit[i] += v; }
    static long prefix(int i) { long s = 0; for (i += OFF; i > 0; i -= i & -i) s += bit[i]; return s; }

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        // event key: x, then type (0 add, 1 query, 2 remove)
        long[] key = new long[2 * n];
        int[] ea = new int[2 * n], eb = new int[2 * n];
        int m = 0;
        for (int i = 0; i < n; i++) {
            int x1 = nextInt(), y1 = nextInt(), x2 = nextInt(), y2 = nextInt();
            if (y1 == y2) {
                key[m] = (((long) x1 + OFF) * 4 + 0) * (2L * n) + m; ea[m] = y1; m++;
                key[m] = (((long) x2 + OFF) * 4 + 2) * (2L * n) + m; ea[m] = y1; m++;
            } else {
                key[m] = (((long) x1 + OFF) * 4 + 1) * (2L * n) + m; ea[m] = y1; eb[m] = y2; m++;
            }
        }
        long[] k2 = Arrays.copyOf(key, m);
        Arrays.sort(k2);
        long total = 0;
        for (long k : k2) {
            int id = (int) (k % (2L * n));
            int type = (int) ((k / (2L * n)) % 4);
            if (type == 0) update(ea[id], 1);
            else if (type == 2) update(ea[id], -1);
            else total += prefix(eb[id]) - prefix(ea[id] - 1);
        }
        System.out.println(total);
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
