import java.io.*;

/** Reference solution: Hotel Queries (CSES 1143). Iterative segment tree for leftmost fit. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int size = 1;
        while (size < n) size <<= 1;
        int[] tree = new int[2 * size];
        for (int i = 0; i < n; i++) tree[size + i] = in.nextInt();
        for (int i = size - 1; i >= 1; i--) tree[i] = Math.max(tree[2 * i], tree[2 * i + 1]);

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < m; i++) {
            int need = in.nextInt();
            int hotel = 0;
            if (tree[1] >= need) {
                int idx = 1;
                while (idx < size) {
                    idx <<= 1;
                    if (tree[idx] < need) idx++;  // left child cannot fit: go right
                }
                int pos = idx - size + 1;  // 1-based hotel number
                hotel = pos <= n ? pos : 0;
                int leaf = size + pos - 1;
                tree[leaf] -= need;
                for (leaf >>= 1; leaf >= 1; leaf >>= 1) {
                    tree[leaf] = Math.max(tree[2 * leaf], tree[2 * leaf + 1]);
                    if (leaf == 1) break;
                }
            }
            if (i > 0) sb.append(' ');
            sb.append(hotel);
        }
        sb.append('\n');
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
