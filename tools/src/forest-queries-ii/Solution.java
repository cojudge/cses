import java.io.*;
import java.util.*;

/** Reference solution: Forest Queries II (CSES 1739). 2D Fenwick tree. */
public class Main {
    static int n;
    static int[][] bit;

    static void add(int y, int x, int d) {
        for (int i = y; i <= n; i += i & -i) for (int j = x; j <= n; j += j & -j) bit[i][j] += d;
    }

    static int sum(int y, int x) {
        int s = 0;
        for (int i = y; i > 0; i -= i & -i) for (int j = x; j > 0; j -= j & -j) s += bit[i][j];
        return s;
    }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        int q = nextInt();
        boolean[][] tree = new boolean[n + 1][n + 1];
        bit = new int[n + 1][n + 1];
        for (int y = 1; y <= n; y++)
            for (int x = 1; x <= n; x++) {
                int b = in.read();
                while (b != '.' && b != '*') b = in.read();
                if (b == '*') { tree[y][x] = true; bit[y][x] = 1; }
            }
        // O(n^2) Fenwick construction: push each cell's value to its parent
        for (int y = 1; y <= n; y++) for (int x = 1; x <= n; x++) { int px = x + (x & -x); if (px <= n) bit[y][px] += bit[y][x]; }
        for (int y = 1; y <= n; y++) { int py = y + (y & -y); if (py <= n) for (int x = 1; x <= n; x++) bit[py][x] += bit[y][x]; }
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            if (nextInt() == 1) {
                int y = nextInt(), x = nextInt();
                tree[y][x] = !tree[y][x];
                add(y, x, tree[y][x] ? 1 : -1);
            } else {
                int y1 = nextInt(), x1 = nextInt(), y2 = nextInt(), x2 = nextInt();
                sb.append(sum(y2, x2) - sum(y1 - 1, x2) - sum(y2, x1 - 1) + sum(y1 - 1, x1 - 1)).append('\n');
            }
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
