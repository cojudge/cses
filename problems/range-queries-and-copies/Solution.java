import java.io.*;
import java.util.*;

/** Reference solution: Range Queries and Copies (CSES 1737). Persistent segment tree in flat arrays. */
public class Main {
    static int[] L, R;
    static long[] S;
    static int cnt = 0;

    static int build(int l, int r, long[] t) {
        int v = cnt++;
        if (l == r) { S[v] = t[l]; return v; }
        int m = (l + r) >> 1;
        L[v] = build(l, m, t); R[v] = build(m + 1, r, t);
        S[v] = S[L[v]] + S[R[v]];
        return v;
    }

    static int set(int old, int l, int r, int pos, long val) {
        int v = cnt++;
        if (l == r) { S[v] = val; return v; }
        int m = (l + r) >> 1;
        L[v] = L[old]; R[v] = R[old];
        if (pos <= m) L[v] = set(L[old], l, m, pos, val); else R[v] = set(R[old], m + 1, r, pos, val);
        S[v] = S[L[v]] + S[R[v]];
        return v;
    }

    static long sum(int v, int l, int r, int a, int b) {
        if (b < l || r < a) return 0;
        if (a <= l && r <= b) return S[v];
        int m = (l + r) >> 1;
        return sum(L[v], l, m, a, b) + sum(R[v], m + 1, r, a, b);
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        long[] t = new long[n + 1];
        for (int i = 1; i <= n; i++) t[i] = nextInt();
        int cap = 2 * n + 20 * q + 10;
        L = new int[cap]; R = new int[cap]; S = new long[cap];
        int[] roots = new int[q + 2];
        int arrays = 1;
        roots[1] = build(1, n, t);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int type = nextInt(), k = nextInt();
            if (type == 1) { int a = nextInt(); roots[k] = set(roots[k], 1, n, a, nextInt()); }
            else if (type == 2) { int a = nextInt(), b = nextInt(); sb.append(sum(roots[k], 1, n, a, b)).append('\n'); }
            else roots[++arrays] = roots[k];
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
