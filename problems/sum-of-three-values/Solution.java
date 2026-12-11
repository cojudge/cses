import java.io.*;
import java.util.*;

/** Reference solution: Sum of Three Values (CSES 1641). */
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
        long x = nl();
        long[] key = new long[n];
        for (int i = 0; i < n; i++) key[i] = (nl() << 20) | i;     // value, index (n < 2^20)
        Arrays.sort(key);
        for (int i = 0; i + 2 < n; i++) {
            int lo = i + 1, hi = n - 1;
            long need = x - (key[i] >> 20);
            while (lo < hi) {
                long s = (key[lo] >> 20) + (key[hi] >> 20);
                if (s == need) {
                    System.out.println(((key[i] & 0xFFFFF) + 1) + " " + ((key[lo] & 0xFFFFF) + 1) + " " + ((key[hi] & 0xFFFFF) + 1));
                    return;
                }
                if (s < need) lo++; else hi--;
            }
        }
        System.out.println("IMPOSSIBLE");
    }
}
