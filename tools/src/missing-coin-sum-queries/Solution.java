import java.io.*;
import java.util.*;

/**
 * Reference solution: Missing Coin Sum Queries (CSES 2184).
 * Coins grouped by bit length; per group: sorted positions, prefix sums, sparse table of minimums.
 */
public class Main {
    static final int G = 30;
    static int[][] pos;
    static long[][] pre;
    static int[][][] sp;

    static int lowerBound(int[] a, int v) { int lo = 0, hi = a.length; while (lo < hi) { int m = (lo + hi) >>> 1; if (a[m] < v) lo = m + 1; else hi = m; } return lo; }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        int[] x = new int[n + 1], grp = new int[n + 1], cnt = new int[G];
        for (int i = 1; i <= n; i++) { x[i] = nextInt(); grp[i] = 31 - Integer.numberOfLeadingZeros(x[i]); cnt[grp[i]]++; }
        pos = new int[G][]; pre = new long[G][]; sp = new int[G][][];
        for (int g = 0; g < G; g++) { pos[g] = new int[cnt[g]]; pre[g] = new long[cnt[g] + 1]; }
        int[] fill = new int[G];
        int[][] val = new int[G][];
        for (int g = 0; g < G; g++) val[g] = new int[cnt[g]];
        for (int i = 1; i <= n; i++) { int g = grp[i], k = fill[g]++; pos[g][k] = i; val[g][k] = x[i]; pre[g][k + 1] = pre[g][k] + x[i]; }
        for (int g = 0; g < G; g++) {
            int m = cnt[g], levels = 1;
            while ((1 << levels) <= m) levels++;
            sp[g] = new int[levels][];
            sp[g][0] = val[g];
            for (int j = 1; j < levels; j++) {
                sp[g][j] = new int[m - (1 << j) + 1];
                for (int i = 0; i + (1 << j) <= m; i++) sp[g][j][i] = Math.min(sp[g][j - 1][i], sp[g][j - 1][i + (1 << (j - 1))]);
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int a = nextInt(), b = nextInt();
            long reach = 0; // every sum 0..reach can be formed
            for (int g = 0; g < G; g++) {
                int l = lowerBound(pos[g], a), r = lowerBound(pos[g], b + 1); // [l, r)
                if (l >= r) continue;
                int j = 31 - Integer.numberOfLeadingZeros(r - l);
                int mn = Math.min(sp[g][j][l], sp[g][j][r - (1 << j)]);
                if (mn > reach + 1) break;
                reach += pre[g][r] - pre[g][l];
            }
            sb.append(reach + 1).append('\n');
        }
        System.out.print(sb);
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
