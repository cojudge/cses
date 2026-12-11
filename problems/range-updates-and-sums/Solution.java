import java.io.*;
import java.util.*;

/** Reference solution: Range Updates and Sums (CSES 1735). Lazy segment tree with (assign, add) tags. */
public class Main {
    static int n;
    static long[] sum, setTag, addTag;
    static boolean[] hasSet;

    static void applySet(int v, int len, long val) { sum[v] = val * len; hasSet[v] = true; setTag[v] = val; addTag[v] = 0; }
    static void applyAdd(int v, int len, long val) { sum[v] += val * len; addTag[v] += val; }

    static void push(int v, int l, int r) {
        int m = (l + r) >> 1;
        if (hasSet[v]) { applySet(2 * v, m - l + 1, setTag[v]); applySet(2 * v + 1, r - m, setTag[v]); hasSet[v] = false; }
        if (addTag[v] != 0) { applyAdd(2 * v, m - l + 1, addTag[v]); applyAdd(2 * v + 1, r - m, addTag[v]); addTag[v] = 0; }
    }

    static void update(int v, int l, int r, int a, int b, long val, boolean assign) {
        if (b < l || r < a) return;
        if (a <= l && r <= b) { if (assign) applySet(v, r - l + 1, val); else applyAdd(v, r - l + 1, val); return; }
        push(v, l, r);
        int m = (l + r) >> 1;
        update(2 * v, l, m, a, b, val, assign);
        update(2 * v + 1, m + 1, r, a, b, val, assign);
        sum[v] = sum[2 * v] + sum[2 * v + 1];
    }

    static long query(int v, int l, int r, int a, int b) {
        if (b < l || r < a) return 0;
        if (a <= l && r <= b) return sum[v];
        push(v, l, r);
        int m = (l + r) >> 1;
        return query(2 * v, l, m, a, b) + query(2 * v + 1, m + 1, r, a, b);
    }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        int q = nextInt();
        sum = new long[4 * n]; setTag = new long[4 * n]; addTag = new long[4 * n]; hasSet = new boolean[4 * n];
        for (int i = 1; i <= n; i++) update(1, 1, n, i, i, nextInt(), true);
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int type = nextInt(), a = nextInt(), b = nextInt();
            if (type == 3) sb.append(query(1, 1, n, a, b)).append('\n');
            else update(1, 1, n, a, b, nextInt(), type == 2);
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
