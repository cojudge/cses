import java.io.*;

/** Reference solution: Filled Subgrid Count II (CSES 3414). */
public class Main {
    public static void main(String[] args) throws IOException {
        byte[] all = System.in.readAllBytes();
        int[] pos = {0};
        int n = nextInt(all, pos);
        int k = nextInt(all, pos);
        byte[] grid = new byte[n * n];
        int idx = 0;
        for (byte b : all) {
            if (b >= 'A' && b <= 'Z' && idx < grid.length) {
                grid[idx++] = (byte) (b - 'A');
            }
        }

        long[] answer = new long[k];
        int[] heights = new int[n];
        long[] endsAt = new long[n];
        int[] stack = new int[n];

        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (i > 0 && grid[(i - 1) * n + j] == grid[i * n + j]) heights[j]++;
                else heights[j] = 1;
            }
            // Maximal blocks of one letter in row i: within a block the
            // heights are a histogram for that letter, and endsAt[c] is
            // the number of monochromatic rectangles whose bottom side
            // lies on row i and whose right side is column c. With p the
            // previous strictly smaller height,
            //   endsAt[c] = heights[c] * (c - p) + endsAt[p].
            int j = 0;
            while (j < n) {
                int l = j;
                while (j + 1 < n && grid[i * n + j + 1] == grid[i * n + l]) j++;
                int r = j;
                int top = 0;
                for (int c = l; c <= r; c++) {
                    while (top > 0 && heights[stack[top - 1]] >= heights[c]) top--;
                    int p = (top > 0) ? stack[top - 1] : l - 1;
                    endsAt[c] = heights[c] * (long) (c - p) + (p >= l ? endsAt[p] : 0);
                    answer[grid[i * n + c]] += endsAt[c];
                    stack[top++] = c;
                }
                j++;
            }
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < k; i++) out.append(answer[i]).append('\n');
        System.out.print(out);
    }

    static int nextInt(byte[] all, int[] pos) {
        int p = pos[0];
        while (p < all.length && (all[p] < '0' || all[p] > '9')) p++;
        int value = 0;
        while (p < all.length && all[p] >= '0' && all[p] <= '9') {
            value = value * 10 + (all[p] - '0');
            p++;
        }
        pos[0] = p;
        return value;
    }
}
