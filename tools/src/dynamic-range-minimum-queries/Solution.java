import java.io.*;

/** Reference solution: Dynamic Range Minimums Queries (CSES 1649). Iterative segment tree. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        int size = 1;
        while (size < n) size <<= 1;
        int[] tree = new int[2 * size];
        java.util.Arrays.fill(tree, Integer.MAX_VALUE);
        for (int i = 0; i < n; i++) tree[size + i] = in.nextInt();
        for (int i = size - 1; i >= 1; i--) tree[i] = Math.min(tree[2 * i], tree[2 * i + 1]);

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int type = in.nextInt();
            if (type == 1) {
                int k = in.nextInt() - 1;
                int u = in.nextInt();
                int idx = size + k;
                tree[idx] = u;
                for (idx >>= 1; idx >= 1; idx >>= 1) {
                    tree[idx] = Math.min(tree[2 * idx], tree[2 * idx + 1]);
                    if (idx == 1) break;
                }
            } else {
                int a = in.nextInt() - 1 + size;
                int b = in.nextInt() - 1 + size;
                int best = Integer.MAX_VALUE;
                while (a <= b) {
                    if ((a & 1) == 1) best = Math.min(best, tree[a++]);
                    if ((b & 1) == 0) best = Math.min(best, tree[b--]);
                    a >>= 1;
                    b >>= 1;
                }
                sb.append(best).append('\n');
            }
        }
        System.out.print(sb);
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
