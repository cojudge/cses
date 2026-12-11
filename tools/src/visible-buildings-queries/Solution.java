import java.io.*;
import java.util.*;

/** Reference solution: Visible Buildings Queries (CSES 3304). Binary lifting on "next strictly taller". */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        int[] h = new int[n];
        for (int i = 0; i < n; i++) h[i] = nextInt();
        final int LOG = 17;
        int[][] up = new int[LOG][n + 1];
        int[] st = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            while (top > 0 && h[st[top - 1]] <= h[i]) top--;
            up[0][i] = top == 0 ? n : st[top - 1];
            st[top++] = i;
        }
        up[0][n] = n;
        for (int j = 1; j < LOG; j++) for (int i = 0; i <= n; i++) up[j][i] = up[j - 1][up[j - 1][i]];
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int cur = nextInt() - 1, b = nextInt() - 1, cnt = 1;
            for (int j = LOG - 1; j >= 0; j--) if (up[j][cur] <= b) { cur = up[j][cur]; cnt += 1 << j; }
            sb.append(cnt).append('\n');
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
