import java.io.*;
import java.util.Arrays;
import java.util.TreeMap;

/**
 * Reference solution: List of Sums (CSES 2414).
 *
 * Sort the pair sums. For the sorted reconstruction, the two smallest
 * sums are a0+a1 and a0+a2, and a1+a2 is some element v of the list.
 * Trying candidate values v (in increasing order) determines
 * a0 = (b0+b1-v)/2, a1 and a2; then the smallest remaining sum minus
 * a0 gives the next element, whose pair sums with all elements
 * found so far are removed from the multiset. The correct v (from
 * any valid original list) always leads to a full reconstruction.
 */
public class Main {
    static boolean removeOne(TreeMap<Long, Integer> counts, long value) {
        Integer c = counts.get(value);
        if (c == null) return false;
        if (c == 1) counts.remove(value);
        else counts.put(value, c - 1);
        return true;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = n * (n - 1) / 2;
        long[] b = new long[m];
        for (int i = 0; i < m; i++) b[i] = nextLong(in);
        Arrays.sort(b);

        TreeMap<Long, Integer> baseCounts = new TreeMap<>();
        for (long v : b) baseCounts.merge(v, 1, Integer::sum);

        long b0 = b[0], b1 = b[1], b2 = b[2];
        long[] answer = null;

        // Distinct candidate values for a1 + a2, in increasing order.
        for (int idx = 0; idx < m && answer == null; idx++) {
            long v = b[idx];
            if (idx > 0 && v == b[idx - 1]) continue;
            if (v < b2) continue;
            long numerator = b0 + b1 - v;
            if (numerator < 2 || (numerator & 1L) != 0) continue;
            long a0 = numerator / 2;
            long a1 = b0 - a0;
            long a2 = b1 - a0;
            if (a0 < 1 || a1 < a0 || a2 < a1) continue;

            TreeMap<Long, Integer> rem = new TreeMap<>(baseCounts);
            if (!removeOne(rem, b0) || !removeOne(rem, b1) || !removeOne(rem, v)) continue;

            long[] g = new long[n];
            g[0] = a0;
            g[1] = a1;
            g[2] = a2;
            int len = 3;
            boolean ok = true;
            while (len < n && ok) {
                if (rem.isEmpty()) {
                    ok = false;
                    break;
                }
                long smallest = rem.firstKey();
                long x = smallest - a0;
                if (x < 1 || x < g[len - 1]) {
                    ok = false;
                    break;
                }
                for (int i = 0; i < len; i++) {
                    if (!removeOne(rem, x + g[i])) {
                        ok = false;
                        break;
                    }
                }
                if (ok) g[len++] = x;
            }
            if (ok && len == n && rem.isEmpty()) answer = g;
        }

        if (answer == null) throw new IllegalStateException("no reconstruction found");
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(' ');
            out.append(answer[i]);
        }
        System.out.println(out);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
