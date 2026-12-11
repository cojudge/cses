import java.io.*;
import java.util.*;

/** Reference solution: Increasing Array Queries (CSES 2416). Binary lifting over "next strictly larger" blocks. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        long[] x = new long[n + 1], pre = new long[n + 1];
        for (int i = 0; i < n; i++) { x[i] = nextInt(); pre[i + 1] = pre[i] + x[i]; }
        final int LOG = 18;
        int[][] up = new int[LOG][n + 1];
        long[][] cost = new long[LOG][n + 1]; // sum of prefix maxima over the jumped blocks
        int[] st = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            while (top > 0 && x[st[top - 1]] <= x[i]) top--;
            up[0][i] = top == 0 ? n : st[top - 1];
            cost[0][i] = x[i] * (up[0][i] - i);
            st[top++] = i;
        }
        up[0][n] = n;
        for (int j = 1; j < LOG; j++)
            for (int i = 0; i <= n; i++) {
                int mid = up[j - 1][i];
                up[j][i] = up[j - 1][mid];
                cost[j][i] = cost[j - 1][i] + cost[j - 1][mid];
            }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int a = nextInt() - 1, b = nextInt() - 1, cur = a;
            long total = 0;
            for (int j = LOG - 1; j >= 0; j--) if (up[j][cur] <= b) { total += cost[j][cur]; cur = up[j][cur]; }
            total += x[cur] * (b - cur + 1);
            sb.append(total - (pre[b + 1] - pre[a])).append('\n');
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
