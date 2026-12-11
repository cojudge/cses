import java.io.*;
import java.util.*;

/** Reference solution: Binary Subsequences (CSES 2430). Gain-pair Euclid construction. */
public class Main {
    static long subtractiveSteps(long a, long b) {
        long steps = 0;
        while (!(a == 1 && b == 1)) {
            if (a > b) {
                long q = a / b, r = a % b;
                if (r == 0) {
                    steps += q - 1;
                    a = b;
                } else {
                    steps += q;
                    a = r;
                }
            } else {
                long q = b / a, r = b % a;
                if (r == 0) {
                    steps += q - 1;
                    b = a;
                } else {
                    steps += q;
                    b = r;
                }
            }
        }
        return steps;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        long n = in.nextLong();
        long S = n + 2;

        // Invariant: with gains (g0, g1) for appending 0/1 again, the
        // total subsequence count (incl. empty) is T = g0 + g1 - 1.
        // Moves are (a,b) -> (a, a+b) or (a+b, b) from (1,1); reaching
        // T = n+1 means reaching a coprime pair summing to S, in
        // subtractive-Euclid steps. Search good candidates a.
        TreeSet<Long> cand = new TreeSet<>();
        cand.add(1L);
        cand.add(S - 1);
        for (long p = 1; p < 40; p++) {
            for (long qq = 1; qq < 40; qq++) {
                if (gcd(p, qq) != 1) continue;
                long[][] fracs = {{p, qq}, {qq, p}};
                for (long[] frac : fracs) {
                    long a = (S * frac[0]) / frac[1];
                    for (long v : new long[]{a - 1, a, a + 1}) {
                        if (1 <= v && v < S) cand.add(v);
                    }
                }
            }
        }
        for (long pw = 1; pw < S; pw *= 2) {
            for (long v : new long[]{pw - 1, pw, pw + 1, S - pw - 1, S - pw, S - pw + 1}) {
                if (1 <= v && v < S) cand.add(v);
            }
        }

        long bestA = 1;
        long bestSteps = Long.MAX_VALUE;
        for (long a : cand) {
            if (gcd(a, S) != 1) continue;
            long steps = subtractiveSteps(a, S - a);
            if (steps < bestSteps) {
                bestSteps = steps;
                bestA = a;
            }
        }

        StringBuilder rev = new StringBuilder();
        long x = bestA, y = S - bestA;
        while (!(x == 1 && y == 1)) {
            if (x > y) {
                rev.append('1');
                x -= y;
            } else {
                rev.append('0');
                y -= x;
            }
        }
        System.out.print(rev.reverse().toString() + "\n");
    }

    static long gcd(long a, long b) {
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return a;
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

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
