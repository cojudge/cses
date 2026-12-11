import java.io.*;
import java.util.*;

/** Reference solution: System of Linear Equations (CSES 3154). Gauss-Jordan elimination mod p. */
public class Main {
    static final long P = 1_000_000_007L;

    static long inv(long a) { long r = 1, e = P - 2; a %= P; while (e > 0) { if ((e & 1) == 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt();
        long[][] a = new long[n][m + 1];
        for (int i = 0; i < n; i++) for (int j = 0; j <= m; j++) a[i][j] = nextInt();
        int[] pivotCol = new int[n];
        int row = 0;
        for (int col = 0; col < m && row < n; col++) {
            int sel = -1;
            for (int i = row; i < n; i++) if (a[i][col] != 0) { sel = i; break; }
            if (sel < 0) continue;
            long[] t = a[sel]; a[sel] = a[row]; a[row] = t;
            long iv = inv(a[row][col]);
            for (int j = col; j <= m; j++) a[row][j] = a[row][j] * iv % P;
            for (int i = 0; i < n; i++) {
                if (i == row || a[i][col] == 0) continue;
                long f = a[i][col];
                long[] ai = a[i], ar = a[row];
                for (int j = col; j <= m; j++) { ai[j] = (ai[j] - f * ar[j]) % P; if (ai[j] < 0) ai[j] += P; }
            }
            pivotCol[row++] = col;
        }
        for (int i = row; i < n; i++) if (a[i][m] != 0) { System.out.println(-1); return; }
        long[] x = new long[m];
        for (int i = 0; i < row; i++) x[pivotCol[i]] = a[i][m]; // free variables stay 0
        StringBuilder sb = new StringBuilder();
        for (int j = 0; j < m; j++) sb.append(x[j]).append(j == m - 1 ? '\n' : ' ');
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
