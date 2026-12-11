import java.io.*;
import java.util.*;

/** Reference solution: Maximum Subarray Sum II (CSES 1644). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }

    public static void main(String[] args) throws IOException {
        int n = ni(), a = ni(), b = ni();
        long[] p = new long[n + 1];
        for (int i = 1; i <= n; i++) p[i] = p[i - 1] + nl();
        int[] dq = new int[n + 1];                // indices j with increasing p[j]
        int head = 0, tail = 0;
        long best = Long.MIN_VALUE;
        for (int i = a; i <= n; i++) {
            int j = i - a;                        // newest start that is allowed now
            while (tail > head && p[dq[tail - 1]] >= p[j]) tail--;
            dq[tail++] = j;
            while (dq[head] < i - b) head++;      // too far away: subarray would be longer than b
            best = Math.max(best, p[i] - p[dq[head]]);
        }
        System.out.println(best);
    }
}
