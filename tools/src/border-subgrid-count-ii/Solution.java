import java.io.*;

/** Reference solution: Border Subgrid Count II (CSES 3418). */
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

        // right[cell] = length of the run of equal letters ending at
        // the cell extending left.
        short[] right = new short[n * n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int cell = i * n + j;
                right[cell] = (short) (j > 0 && grid[cell - 1] == grid[cell]
                        ? right[cell - 1] + 1 : 1);
            }
        }

        // Fix the top and bottom rows. colMono[j] says the column
        // segment between them is monochromatic. For a right side j
        // with colMono[j] true, the left side must lie at or after both
        // horizontal run starts in the top and bottom rows and at a
        // monochromatic column; those left sides are counted with a
        // prefix count of colMono.
        long[] answer = new long[k];
        boolean[] colMono = new boolean[n];
        int[] pref = new int[n + 1];
        for (int top = 0; top < n; top++) {
            for (int j = 0; j < n; j++) colMono[j] = true;
            for (int bottom = top; bottom < n; bottom++) {
                if (bottom > top) {
                    for (int j = 0; j < n; j++) {
                        if (grid[bottom * n + j] != grid[(bottom - 1) * n + j]) {
                            colMono[j] = false;
                        }
                    }
                }
                pref[0] = 0;
                for (int j = 0; j < n; j++) pref[j + 1] = pref[j] + (colMono[j] ? 1 : 0);
                for (int j = 0; j < n; j++) {
                    if (!colMono[j]) continue;
                    int leftmost = Math.max(j - right[top * n + j] + 1,
                                            j - right[bottom * n + j] + 1);
                    answer[grid[bottom * n + j]] += pref[j + 1] - pref[leftmost];
                }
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
