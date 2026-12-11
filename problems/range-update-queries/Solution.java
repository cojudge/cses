import java.io.*;

/** Reference solution: Range Update Queries (CSES 1651). Fenwick difference array. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        long[] x = new long[n + 1];
        for (int i = 1; i <= n; i++) x[i] = in.nextInt();
        long[] bit = new long[n + 3];

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int type = in.nextInt();
            if (type == 1) {
                int a = in.nextInt(), b = in.nextInt();
                long u = in.nextInt();
                add(bit, a, u);
                if (b < n) add(bit, b + 1, -u);
            } else {
                int k = in.nextInt();
                sb.append(x[k] + prefix(bit, k)).append('\n');
            }
        }
        System.out.print(sb);
    }

    static void add(long[] bit, int idx, long delta) {
        for (int j = idx; j < bit.length; j += j & -j) bit[j] += delta;
    }

    static long prefix(long[] bit, int idx) {
        long s = 0;
        for (int j = idx; j > 0; j -= j & -j) s += bit[j];
        return s;
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            int val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
