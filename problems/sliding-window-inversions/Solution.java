import java.io.*;
import java.util.*;

/** Reference solution: Sliding Window Inversions (CSES 3223). Fenwick tree over compressed values. */
public class Main {
    static int m;
    static int[] bit;

    static void add(int i, int d) { for (; i <= m; i += i & -i) bit[i] += d; }
    static int sum(int i) { int s = 0; for (; i > 0; i -= i & -i) s += bit[i]; return s; }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);
        int[] s = x.clone();
        Arrays.sort(s);
        m = n;
        bit = new int[n + 1];
        int[] r = new int[n];
        // rank = 1 + index of the first occurrence in sorted order, so equal values share a rank
        for (int i = 0; i < n; i++) { int lo = 0, hi = n - 1; while (lo < hi) { int mid = (lo + hi) / 2; if (s[mid] < x[i]) lo = mid + 1; else hi = mid; } r[i] = lo + 1; }
        long inv = 0;
        int size = 0;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            inv += size - sum(r[i]);          // window elements strictly greater than x[i]
            add(r[i], 1); size++;
            if (i >= k) {
                int o = r[i - k];
                add(o, -1); size--;
                inv -= sum(o - 1);            // remaining elements strictly smaller than the leaving one
            }
            if (i >= k - 1) sb.append(inv).append(i == n - 1 ? '\n' : ' ');
        }
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
