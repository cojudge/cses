import java.io.*;

/** Reference solution: Dynamic Range Sum Queries (CSES 1648). Fenwick tree. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        long[] x = new long[n + 1];
        long[] bit = new long[n + 2];
        for (int i = 1; i <= n; i++) {
            x[i] = in.nextInt();
            bit[i] += x[i];
            int j = i + (i & -i);
            if (j <= n) bit[j] += bit[i];
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int type = in.nextInt();
            if (type == 1) {
                int k = in.nextInt();
                long delta = in.nextInt() - x[k];
                x[k] += delta;
                for (int j = k; j <= n; j += j & -j) bit[j] += delta;
            } else {
                int a = in.nextInt(), b = in.nextInt();
                sb.append(prefix(bit, b) - prefix(bit, a - 1)).append('\n');
            }
        }
        System.out.print(sb);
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
