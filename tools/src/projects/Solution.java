import java.io.*;
import java.util.*;

/** Reference solution: Projects (CSES 1140). Sort by end day, DP with binary search. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[] key = new long[n];
        int[] a = new int[n], b = new int[n], p = new int[n];
        for (int i = 0; i < n; i++) {
            a[i] = nextInt(); b[i] = nextInt(); p[i] = nextInt();
            key[i] = ((long) b[i] << 20) | i;
        }
        Arrays.sort(key);
        int[] end = new int[n], st = new int[n], pr = new int[n];
        for (int i = 0; i < n; i++) { int id = (int) (key[i] & ((1 << 20) - 1)); end[i] = b[id]; st[i] = a[id]; pr[i] = p[id]; }
        long[] dp = new long[n + 1]; // dp[i]: best using the first i projects by end day
        for (int i = 0; i < n; i++) {
            // count of projects with end < st[i]
            int lo = 0, hi = i;
            while (lo < hi) { int mid = (lo + hi) >>> 1; if (end[mid] < st[i]) lo = mid + 1; else hi = mid; }
            dp[i + 1] = Math.max(dp[i], dp[lo] + pr[i]);
        }
        System.out.println(dp[n]);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
