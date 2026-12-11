import java.io.*;
import java.util.HashMap;
import java.util.Map;

/**
 * Reference solution: Removing Digits II (CSES 2174).
 *
 * Subtracting the largest digit present is optimal. To count the
 * greedy steps fast for n up to 10^18, process(y, p, f) reduces a
 * p-digit block y by repeatedly subtracting max(f, max digit of y),
 * decomposing by the leading digit of the block; results are
 * memoised on (y, p, f) — only original suffixes of n and values of
 * the form 10^k - s (s <= 9) ever occur, so few hundred states arise.
 */
public class Main {
    static final long[] POW10 = new long[19];

    static {
        POW10[0] = 1;
        for (int i = 1; i < 19; i++) POW10[i] = POW10[i - 1] * 10L;
    }

    static final class Key {
        final long y;
        final int p;
        final int f;

        Key(long y, int p, int f) {
            this.y = y;
            this.p = p;
            this.f = f;
        }

        @Override
        public boolean equals(Object o) {
            if (!(o instanceof Key)) return false;
            Key other = (Key) o;
            return y == other.y && p == other.p && f == other.f;
        }

        @Override
        public int hashCode() {
            long h = y * 1000003L + p * 101L + f;
            return (int) (h ^ (h >>> 32));
        }
    }

    static final Map<Key, long[]> MEMO = new HashMap<>();

    // Returns {steps, overshoot}: subtract max(f, max digit of the
    // p-digit block y) repeatedly until y < 0 (f > 0, overshoot >= 1)
    // or y == 0 (f == 0, overshoot 0).
    static long[] process(long y, int p, int f) {
        Key key = new Key(y, p, f);
        long[] cached = MEMO.get(key);
        if (cached != null) return cached;

        long[] result;
        if (p == 0) {
            result = (f == 0) ? new long[] {0, 0} : new long[] {1, f};
        } else if (p == 1) {
            long steps = 0;
            long v = y;
            while (true) {
                if (v == 0 && f == 0) {
                    result = new long[] {steps, 0};
                    break;
                }
                v -= Math.max(f, v);
                steps++;
                if (v < 0) {
                    result = new long[] {steps, -v};
                    break;
                }
            }
        } else {
            long lead = POW10[p - 1];
            long curDigit = y / lead;
            long suffix = y % lead;
            long total = 0;
            result = null;
            while (true) {
                int eff = (int) Math.max(f, curDigit);
                long[] sub = process(suffix, p - 1, eff);
                total += sub[0];
                if (sub[1] == 0) {
                    result = new long[] {total, 0};
                    break;
                }
                if (curDigit == 0) {
                    result = new long[] {total, sub[1]};
                    break;
                }
                curDigit--;
                suffix = lead - sub[1];
            }
        }
        MEMO.put(key, result);
        return result;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long n = nextLong(in);
        int digits = 1;
        for (long t = n; t >= 10; t /= 10) digits++;
        System.out.println(process(n, digits, 0)[0]);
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
}
