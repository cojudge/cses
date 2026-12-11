import java.io.*;
import java.util.*;

/** Reference solution: Meet in the Middle (CSES 1628). Half enumerations. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long x = in.nextLong();
        long[] t = new long[n];
        for (int i = 0; i < n; i++) t[i] = in.nextLong();

        int n1 = n / 2;
        long[] left = subsetSums(t, 0, n1);
        long[] right = subsetSums(t, n1, n - n1);
        Arrays.sort(right);

        long answer = 0;
        for (long s : left) {
            long need = x - s;
            // Count occurrences of `need` in the sorted right sums.
            answer += upperBound(right, need) - lowerBound(right, need);
        }
        System.out.print(answer + "\n");
    }

    static long[] subsetSums(long[] t, int from, int count) {
        long[] sums = new long[1 << count];
        // sums[mask] = sums[mask without its lowest set bit] + that value.
        for (int mask = 1; mask < sums.length; mask++) {
            int rest = mask & (mask - 1);
            int bit = Integer.numberOfTrailingZeros(mask & -mask);
            sums[mask] = sums[rest] + t[from + bit];
        }
        return sums;
    }

    static int lowerBound(long[] a, long key) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (a[mid] < key) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    static int upperBound(long[] a, long key) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (a[mid] <= key) lo = mid + 1;
            else hi = mid;
        }
        return lo;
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
