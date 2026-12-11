import java.io.*;
import java.util.*;

/** Reference solution: Factory Machines (CSES 1620). */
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
        int n = ni();
        long t = nl();
        long[] k = new long[n];
        long fastest = Long.MAX_VALUE;
        for (int i = 0; i < n; i++) { k[i] = nl(); fastest = Math.min(fastest, k[i]); }
        long lo = 1, hi = fastest * t;           // the fastest machine alone suffices
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long made = 0;
            for (int i = 0; i < n && made < t; i++) made += mid / k[i];
            if (made >= t) hi = mid; else lo = mid + 1;
        }
        System.out.println(lo);
    }
}
