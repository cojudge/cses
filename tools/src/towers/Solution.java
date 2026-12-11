import java.io.*;
import java.util.*;

/** Reference solution: Towers (CSES 1073). */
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
        int[] top = new int[n];   // tower tops, kept non-decreasing
        int towers = 0;
        for (int i = 0; i < n; i++) {
            int k = ni();
            int lo = 0, hi = towers;          // first top strictly greater than k
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (top[mid] > k) hi = mid; else lo = mid + 1;
            }
            top[lo] = k;
            if (lo == towers) towers++;
        }
        System.out.println(towers);
    }
}
