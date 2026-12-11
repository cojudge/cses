import java.io.*;
import java.util.*;

/** Reference solution: Array Division (CSES 1085). */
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
        int n = ni(), k = ni();
        long[] x = new long[n];
        long lo = 0, hi = 0;
        for (int i = 0; i < n; i++) { x[i] = nl(); lo = Math.max(lo, x[i]); hi += x[i]; }
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            int parts = 1;
            long cur = 0;
            for (long v : x) {
                if (cur + v > mid) { parts++; cur = 0; }
                cur += v;
            }
            if (parts <= k) hi = mid; else lo = mid + 1;
        }
        System.out.println(lo);
    }
}
