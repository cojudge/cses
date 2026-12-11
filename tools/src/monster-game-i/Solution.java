import java.io.*;
import java.math.BigInteger;
import java.util.*;

/** Reference solution: Monster Game I (CSES 2084). DP + monotone convex hull trick. */
public class Main {
    // Hull lines y = m * x + b in arrays, used as a deque via head/tail.
    static long[] hm;
    static long[] hb;
    static int head, tail;

    static long evalAt(int idx, long x) {
        return hm[idx] * x + hb[idx];
    }

    // True when the middle line is unnecessary between the other two:
    // the intersection of the first pair is at or after the intersection
    // of the second pair. Slopes are strictly decreasing here (equal
    // slopes are merged on insertion), and the cross-multiplication uses
    // BigInteger to stay exact.
    static boolean isBad(long m1, long b1, long m2, long b2, long m3, long b3) {
        BigInteger left = BigInteger.valueOf(b2 - b1)
                .multiply(BigInteger.valueOf(m2 - m3));
        BigInteger right = BigInteger.valueOf(b3 - b2)
                .multiply(BigInteger.valueOf(m1 - m2));
        return left.compareTo(right) >= 0;
    }

    static void addLine(long m, long b) {
        if (tail > head && hm[tail - 1] == m) {
            if (b >= hb[tail - 1]) return;  // dominated by the existing line
            tail--;                          // the new line dominates it
        }
        while (tail - head >= 2
                && isBad(hm[tail - 2], hb[tail - 2], hm[tail - 1], hb[tail - 1], m, b)) {
            tail--;
        }
        hm[tail] = m;
        hb[tail] = b;
        tail++;
    }

    static long query(long x) {
        while (tail - head >= 2 && evalAt(head + 1, x) <= evalAt(head, x)) {
            head++;
        }
        return evalAt(head, x);
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long x0 = in.nextLong();
        long[] s = new long[n];
        long[] f = new long[n];
        for (int i = 0; i < n; i++) s[i] = in.nextLong();
        for (int i = 0; i < n; i++) f[i] = in.nextLong();

        hm = new long[n + 2];
        hb = new long[n + 2];
        head = tail = 0;
        addLine(x0, 0);  // "previous kill" is escaping everything so far

        long answer = 0;
        for (int i = 0; i < n; i++) {
            // best[i] = min over previous kills j (and the initial skill)
            // of best[j] + s[i] * f[j]: a line per j evaluated at s[i].
            long best = query(s[i]);
            if (i == n - 1) {
                answer = best;
            } else {
                // Slopes f[i] arrive nonincreasing, queries s[i] are
                // nondecreasing: the monotone hull stays valid.
                addLine(f[i], best);
            }
        }
        System.out.print(answer + "\n");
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
