import java.io.*;
import java.util.*;

/**
 * Reference solution: Knuth Division (CSES 2088).
 * The cost equals sum(x[i] * depth(i)) of an optimal alphabetic binary tree, built with Garsia-Wachs in O(n^2).
 */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        final long INF = Long.MAX_VALUE / 4;
        long[] a = new long[n + 2];
        a[0] = INF;
        for (int i = 1; i <= n; i++) a[i] = nextInt();
        a[n + 1] = INF;
        int len = n + 2; // a[0] and a[len-1] are sentinels
        long cost = 0;
        while (len > 3) {
            // smallest k >= 2 with a[k-2] <= a[k] (positions shifted by the left sentinel)
            int k = 2;
            while (k < len - 1 && a[k - 2] > a[k]) k++;
            // merge a[k-2] and a[k-1]
            long s = a[k - 2] + a[k - 1];
            cost += s;
            System.arraycopy(a, k, a, k - 2, len - k);
            len -= 2;
            // move s left: insert it right after the nearest element to the left that is larger
            int j = k - 3;
            while (a[j] <= s) j--;
            System.arraycopy(a, j + 1, a, j + 2, len - (j + 1));
            a[j + 1] = s;
            len++;
        }
        System.out.println(cost);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
