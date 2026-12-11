import java.io.*;

/** Reference solution: Border Subgrid Count I (CSES 3417). */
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

        // right[i*n+j] / up[i*n+j]: lengths of the runs of equal letters
        // ending at (i, j) extending left and up.
        short[] right = new short[n * n];
        short[] up = new short[n * n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int cell = i * n + j;
                byte c = grid[cell];
                right[cell] = (short) (j > 0 && grid[cell - 1] == c ? right[cell - 1] + 1 : 1);
                up[cell] = (short) (i > 0 && grid[cell - n] == c ? up[cell - n] + 1 : 1);
            }
        }

        // A square of side s ending at (i, j) has a monochromatic border
        // (necessarily the letter of (i, j)) iff the bottom and right
        // runs at (i, j) reach s -- so s <= min(right, up) -- and the
        // top row run at (i-s+1, j) and the left column run at
        // (i, j-s+1) also reach s.
        long[] answer = new long[k];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int cell = i * n + j;
                int lim = Math.min(right[cell], up[cell]);
                long count = 0;
                for (int s = 1; s <= lim; s++) {
                    int t = i - s + 1;
                    int l = j - s + 1;
                    if (right[t * n + j] >= s && up[i * n + l] >= s) count++;
                }
                answer[grid[cell]] += count;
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
