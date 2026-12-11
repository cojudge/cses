import java.io.*;
import java.util.Arrays;

/** Reference solution: All Letter Subgrid Count I (CSES 3415). */
public class Main {
    public static void main(String[] args) throws IOException {
        byte[] all = System.in.readAllBytes();
        int[] pos = {0};
        int n = nextInt(all, pos);
        int k = nextInt(all, pos);
        byte[] grid = new byte[n * n];
        int idx = 0;
        boolean[] present = new boolean[k];
        for (byte b : all) {
            if (b >= 'A' && b <= 'Z' && idx < grid.length) {
                grid[idx++] = (byte) (b - 'A');
                if (b - 'A' < k) present[b - 'A'] = true;
            }
        }
        for (boolean p : present) {
            if (!p) {
                System.out.println(0);
                return;
            }
        }

        // best[i*n+j] = side length of the smallest square ending at
        // (i, j) that contains every letter seen so far. For one letter
        // at a time, dist is the Chebyshev distance to its nearest
        // occurrence up-left (0 on the letter itself): the minimum over
        // the three predecessors plus one, which is exactly the side
        // length minus one needed to reach an occurrence.
        int[] best = new int[n * n];
        Arrays.fill(best, 1);
        int inf = n + 5;
        int[] prevDist = new int[n];
        int[] curDist = new int[n];
        Arrays.fill(prevDist, inf);
        for (int letter = 0; letter < k; letter++) {
            Arrays.fill(prevDist, inf);
            for (int i = 0; i < n; i++) {
                for (int j = 0; j < n; j++) {
                    int cell = i * n + j;
                    int d;
                    if (grid[cell] == letter) {
                        d = 0;
                    } else {
                        int m = prevDist[j];
                        if (j > 0) m = Math.min(m, curDist[j - 1]);
                        if (i > 0 && j > 0) m = Math.min(m, prevDist[j - 1]);
                        d = (m >= inf) ? inf : m + 1;
                    }
                    curDist[j] = d;
                    int side = d + 1;
                    if (side > best[cell]) best[cell] = side;
                }
                int[] tmp = prevDist;
                prevDist = curDist;
                curDist = tmp;
            }
        }

        long answer = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int lim = Math.min(i, j) + 1;
                int need = best[i * n + j];
                if (need <= lim) answer += lim - need + 1;
            }
        }
        System.out.println(answer);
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
