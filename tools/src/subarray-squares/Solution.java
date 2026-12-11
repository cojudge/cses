import java.io.*;
import java.util.*;

/** Reference solution: Subarray Squares (CSES 2086). DP + monotone convex hull trick. */
public class Main {
    // Hull lines y = m * x + b in arrays, used as a deque via head/tail.
    static long[] hm;
    static long[] hb;
    static int head, tail;

    static long evalAt(int idx, long x) {
        return hm[idx] * x + hb[idx];
    }

    // Compare a * b with c * d exactly using 128-bit products
    // (Math.multiplyHigh gives the high 64 bits of the signed product).
    static int cmp128(long a, long b, long c, long d) {
        long hi1 = Math.multiplyHigh(a, b);
        long lo1 = a * b;
        long hi2 = Math.multiplyHigh(c, d);
        long lo2 = c * d;
        if (hi1 != hi2) return Long.compare(hi1, hi2);
        return Long.compareUnsigned(lo1, lo2);
    }

    // True when the middle line is unnecessary between the other two.
    static boolean isBad(long m1, long b1, long m2, long b2, long m3, long b3) {
        return cmp128(b2 - b1, m2 - m3, b3 - b2, m1 - m2) >= 0;
    }

    static void addLine(long m, long b) {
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
        int k = in.nextInt();
        long[] prefix = new long[n + 1];
        for (int i = 1; i <= n; i++) prefix[i] = prefix[i - 1] + in.nextLong();

        hm = new long[n + 2];
        hb = new long[n + 2];
        final long INF = (long) 4e18;
        long[] prev = new long[n + 1];
        long[] curr = new long[n + 1];
        Arrays.fill(prev, INF);
        prev[0] = 0;

        for (int layer = 1; layer <= k; layer++) {
            Arrays.fill(curr, INF);
            head = tail = 0;
            for (int i = 1; i <= n; i++) {
                int j = i - 1;  // newest possible previous cut
                if (prev[j] != INF) {
                    // Line for cut after j: -2 * S[j] * X + prev[j] + S[j]^2.
                    addLine(-2 * prefix[j], prev[j] + prefix[j] * prefix[j]);
                }
                if (tail > head) {
                    curr[i] = query(prefix[i]) + prefix[i] * prefix[i];
                }
            }
            long[] tmp = prev;
            prev = curr;
            curr = tmp;
        }
        System.out.print(prev[n] + "\n");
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
