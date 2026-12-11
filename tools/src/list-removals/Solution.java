import java.io.*;

/** Reference solution: List Removals (CSES 1749). Fenwick tree with find-by-order. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int[] x = new int[n + 1];
        for (int i = 1; i <= n; i++) x[i] = in.nextInt();
        int[] bit = new int[n + 2];
        for (int i = 1; i <= n; i++) {
            bit[i] += 1;
            int j = i + (i & -i);
            if (j <= n) bit[j] += bit[i];
        }
        int highest = 1;
        while ((highest << 1) <= n) highest <<= 1;

        StringBuilder sb = new StringBuilder();
        for (int removed = 0; removed < n; removed++) {
            int k = in.nextInt();  // rank among the still-present elements
            int idx = 0;
            for (int step = highest; step > 0; step >>= 1) {
                int next = idx + step;
                if (next <= n && bit[next] < k) {
                    idx = next;
                    k -= bit[next];
                }
            }
            int pos = idx + 1;
            if (removed > 0) sb.append(' ');
            sb.append(x[pos]);
            for (int j = pos; j <= n; j += j & -j) bit[j]--;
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
