import java.io.*;

/**
 * Reference solution: Maximum Building II (CSES 1148).
 *
 * For each row as histogram bottom, heights are consecutive '.'
 * upward. For column j with height Hj acting as the designated
 * (leftmost) minimum over an interval, the numbers of intervals of
 * each width containing j with j as leftmost minimum form a
 * trapezoid f(w) over w (left choices A, right choices B). Every
 * such interval contributes 1 to ans[H][w] for all H = 1..Hj.
 * Contributions are added with difference arrays: second
 * differences over w (only O(1) breakpoints of the trapezoid) and
 * range updates over H. Reconstruction is two prefix sweeps.
 */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        char[][] grid = new char[n][];
        for (int i = 0; i < n; i++) grid[i] = nextToken(in).toCharArray();

        // diff2[a][b]: second difference over b of (ans[a][b]-ans[a-1][b]).
        long[][] diff2 = new long[n + 2][m + 3];
        int[] heights = new int[m];
        int[] prevLess = new int[m];
        int[] nextLessEq = new int[m];
        int[] stack = new int[m];

        for (int r = 0; r < n; r++) {
            for (int j = 0; j < m; j++) {
                heights[j] = (grid[r][j] == '*') ? 0 : heights[j] + 1;
            }
            int sp = 0;
            for (int j = 0; j < m; j++) {
                while (sp > 0 && heights[stack[sp - 1]] >= heights[j]) sp--;
                prevLess[j] = (sp == 0) ? -1 : stack[sp - 1];
                stack[sp++] = j;
            }
            sp = 0;
            for (int j = m - 1; j >= 0; j--) {
                while (sp > 0 && heights[stack[sp - 1]] > heights[j]) sp--;
                nextLessEq[j] = (sp == 0) ? m : stack[sp - 1];
                stack[sp++] = j;
            }
            for (int j = 0; j < m; j++) {
                int hj = heights[j];
                if (hj == 0) continue;
                int A = j - prevLess[j];
                int B = nextLessEq[j] - j;
                addTrapezoid(diff2, n, m, A, B, hj);
            }
        }

        long[][] ans = new long[n + 1][m + 1];
        for (int a = 1; a <= n; a++) {
            long slope = 0;
            long val = 0;
            for (int b = 1; b <= m; b++) {
                slope += diff2[a][b];
                val += slope;
                ans[a][b] = ans[a - 1][b] + val;
            }
        }

        StringBuilder out = new StringBuilder();
        for (int a = 1; a <= n; a++) {
            for (int b = 1; b <= m; b++) {
                out.append(ans[a][b]).append(' ');
            }
            out.append('\n');
        }
        System.out.print(out);
    }

    // f(w) = #{(lw, rw) : 1<=lw<=A, 1<=rw<=B, lw+rw-1=w}
    static long trapF(int A, int B, int w) {
        if (w < 1) return 0;
        int lo = Math.max(1, w + 1 - B);
        int hi = Math.min(A, w);
        return Math.max(0, hi - lo + 1);
    }

    static void addTrapezoid(long[][] diff2, int n, int m, int A, int B, int hj) {
        int[] cand = {1, 2, Math.min(A, B) + 1, Math.max(A, B) + 1, A + B - 1, A + B, A + B + 1};
        java.util.Arrays.sort(cand);
        int prev = -1;
        for (int w : cand) {
            if (w == prev) continue;
            prev = w;
            if (w < 1 || w > m) continue;
            long fb = trapF(A, B, w) - 2 * trapF(A, B, w - 1) + trapF(A, B, w - 2);
            if (fb != 0) {
                diff2[1][w] += fb;
                if (hj + 1 <= n) diff2[hj + 1][w] -= fb;
            }
        }
    }

    static String nextToken(DataInputStream in) throws IOException {
        int b = in.read();
        while (b != -1 && b <= ' ') b = in.read();
        StringBuilder sb = new StringBuilder();
        while (b != -1 && b > ' ') {
            sb.append((char) b);
            b = in.read();
        }
        return sb.toString();
    }

    static int nextInt(DataInputStream in) throws IOException {
        return Integer.parseInt(nextToken(in));
    }
}
