import java.io.*;
import java.util.*;

/** Reference solution: Sum of Four Values (CSES 1642). */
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
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = nl();
        // sum of a pair (i, j) with i < j and j < k, stored before the pair (k, l) is examined
        HashMap<Long, int[]> seen = new HashMap<>();
        for (int k = 1; k < n; k++) {
            for (int l = k + 1; l < n; l++) {
                int[] p = seen.get(x - a[k] - a[l]);
                if (p != null) {
                    System.out.println((p[0] + 1) + " " + (p[1] + 1) + " " + (k + 1) + " " + (l + 1));
                    return;
                }
            }
            for (int i = 0; i < k; i++) seen.putIfAbsent(a[i] + a[k], new int[]{i, k});
        }
        System.out.println("IMPOSSIBLE");
    }
}
