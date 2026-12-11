import java.io.*;
import java.util.*;

/** Reference solution: Prefix Sum Queries (CSES 2166). Bottom-up segment tree of (sum, best prefix). */
public class Main {
    static int size;
    static long[] sum, pre;

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        size = 1;
        while (size < n) size <<= 1;
        sum = new long[2 * size]; pre = new long[2 * size];
        for (int i = 0; i < n; i++) { sum[size + i] = nextInt(); pre[size + i] = Math.max(0, sum[size + i]); }
        for (int v = size - 1; v >= 1; v--) pull(v);
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int type = nextInt(), a = nextInt(), b = nextInt();
            if (type == 1) {
                int v = size + a - 1;
                sum[v] = b; pre[v] = Math.max(0, b);
                for (v >>= 1; v >= 1; v >>= 1) pull(v);
            } else {
                long ls = 0, lp = 0, rs = 0, rp = 0; // left accumulator, right accumulator
                int l = a - 1 + size, r = b + size;
                while (l < r) {
                    if ((l & 1) == 1) { lp = Math.max(lp, ls + pre[l]); ls += sum[l]; l++; }
                    if ((r & 1) == 1) { r--; rp = Math.max(pre[r], sum[r] + rp); rs += sum[r]; }
                    l >>= 1; r >>= 1;
                }
                sb.append(Math.max(lp, ls + rp)).append('\n');
            }
        }
        System.out.print(sb);
    }

    static void pull(int v) {
        sum[v] = sum[2 * v] + sum[2 * v + 1];
        pre[v] = Math.max(pre[2 * v], sum[2 * v] + pre[2 * v + 1]);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
