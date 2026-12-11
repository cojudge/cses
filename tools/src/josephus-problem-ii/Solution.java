import java.io.*;
import java.util.*;

/** Reference solution: Josephus Problem II (CSES 2163). */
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
        long k = nl();
        int[] bit = new int[n + 1];
        for (int i = 1; i <= n; i++) {          // build a Fenwick tree of all ones in O(n)
            bit[i] += 1;
            int j = i + (i & -i);
            if (j <= n) bit[j] += bit[i];
        }
        int top = Integer.highestOneBit(n);
        StringBuilder sb = new StringBuilder();
        int idx = 0;                            // 0-based index among the remaining children
        for (int m = n; m >= 1; m--) {
            idx = (int) ((idx + k) % m);
            // find the (idx+1)-th remaining child
            int need = idx + 1, p = 0;
            for (int step = top; step > 0; step >>= 1) {
                if (p + step <= n && bit[p + step] < need) { p += step; need -= bit[p]; }
            }
            int child = p + 1;
            sb.append(child);
            if (m > 1) sb.append(' ');
            for (int i = child; i <= n; i += i & -i) bit[i]--;
        }
        System.out.println(sb);
    }
}
