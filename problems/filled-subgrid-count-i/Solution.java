import java.io.*;

/** Reference solution: Filled Subgrid Count I (CSES 3413). */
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
        int[] prev = new int[n];
        int[] cur = new int[n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int c = grid[i * n + j];
                int v = 1;
                if (i > 0 && j > 0
                        && grid[(i - 1) * n + j] == c
                        && grid[i * n + j - 1] == c
                        && grid[(i - 1) * n + j - 1] == c) {
                    v = 1 + Math.min(prev[j], Math.min(cur[j - 1], prev[j - 1]));
                }
                cur[j] = v;
                answer[c] += v;
            }
            int[] tmp = prev;
            prev = cur;
            cur = tmp;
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
