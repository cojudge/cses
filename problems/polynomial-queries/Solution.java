import java.io.*;
import java.util.*;

/** Reference solution: Polynomial Queries (CSES 1736). Lazy segment tree with arithmetic-progression tags. */
public class Main {
    static int n;
    static long[] sum, first, diff;

    static void apply(int v, int l, int r, long f, long d) {
        long len = r - l + 1;
        sum[v] += f * len + d * len * (len - 1) / 2;
        first[v] += f; diff[v] += d;
    }

    static void push(int v, int l, int r) {
        if (first[v] == 0 && diff[v] == 0) return;
        int m = (l + r) >> 1;
        apply(2 * v, l, m, first[v], diff[v]);
        apply(2 * v + 1, m + 1, r, first[v] + diff[v] * (m - l + 1), diff[v]);
        first[v] = diff[v] = 0;
    }

    static void update(int v, int l, int r, int a, int b) {
        if (b < l || r < a) return;
        if (a <= l && r <= b) { apply(v, l, r, l - a + 1, 1); return; }
        push(v, l, r);
        int m = (l + r) >> 1;
        update(2 * v, l, m, a, b);
        update(2 * v + 1, m + 1, r, a, b);
        sum[v] = sum[2 * v] + sum[2 * v + 1];
    }

    static long query(int v, int l, int r, int a, int b) {
        if (b < l || r < a) return 0;
        if (a <= l && r <= b) return sum[v];
        push(v, l, r);
        int m = (l + r) >> 1;
        return query(2 * v, l, m, a, b) + query(2 * v + 1, m + 1, r, a, b);
    }

    static void build(int v, int l, int r, long[] t) {
        if (l == r) { sum[v] = t[l]; return; }
        int m = (l + r) >> 1;
        build(2 * v, l, m, t); build(2 * v + 1, m + 1, r, t);
        sum[v] = sum[2 * v] + sum[2 * v + 1];
    }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        int q = nextInt();
        long[] t = new long[n + 1];
        for (int i = 1; i <= n; i++) t[i] = nextInt();
        sum = new long[4 * n]; first = new long[4 * n]; diff = new long[4 * n];
        build(1, 1, n, t);
        StringBuilder sb = new StringBuilder();
        for (int k = 0; k < q; k++) {
            int type = nextInt(), a = nextInt(), b = nextInt();
            if (type == 1) update(1, 1, n, a, b);
            else sb.append(query(1, 1, n, a, b)).append('\n');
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
