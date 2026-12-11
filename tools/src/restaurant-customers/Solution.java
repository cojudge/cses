import java.io.*;
import java.util.*;

/** Reference solution: Restaurant Customers (CSES 1619). */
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
        long[] ev = new long[2 * n];
        for (int i = 0; i < n; i++) {
            long a = nl(), b = nl();
            ev[2 * i] = a * 2 + 1;   // arrival
            ev[2 * i + 1] = b * 2;   // leaving
        }
        Arrays.sort(ev);
        int cur = 0, best = 0;
        for (long e : ev) {
            if ((e & 1) == 1) { cur++; best = Math.max(best, cur); }
            else cur--;
        }
        System.out.println(best);
    }
}
