import java.io.*;
import java.util.Arrays;

/** Reference solution: All Letter Subgrid Count II (CSES 3416). */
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
        int fullMask = (1 << k) - 1;
        long answer = 0;
        int[] maskCol = new int[n];
        int[] last = new int[26];

        // Fix the top and bottom rows of a strip. maskCol[j] is the set
        // of letters in column j within the strip. Sweeping the right
        // side j, last[c] is the last column <= j containing letter c.
        // A rectangle in this strip ending at column j contains all
        // letters iff its left side is at most min_c last[c], giving
        // min_c last[c] + 1 choices for the left side.
        for (int top = 0; top < n; top++) {
            Arrays.fill(maskCol, 0);
            for (int bottom = top; bottom < n; bottom++) {
                for (int j = 0; j < n; j++) {
                    maskCol[j] |= 1 << grid[bottom * n + j];
                }
                Arrays.fill(last, 0, k, -1);
                int curMin = -1;
                int minCnt = k;
                for (int j = 0; j < n; j++) {
                    int mask = maskCol[j];
                    int mm = mask;
                    while (mm != 0) {
                        int b = Integer.numberOfTrailingZeros(mm);
                        mm &= mm - 1;
                        if (b >= k) continue;
                        if (last[b] == curMin) minCnt--;
                        last[b] = j;
                    }
                    if (minCnt == 0) {
                        if (mask == fullMask) {
                            curMin = j;
                            minCnt = k;
                        } else {
                            int complement = fullMask & ~mask;
                            int newMin = Integer.MAX_VALUE;
                            int cnt = 0;
                            while (complement != 0) {
                                int b = Integer.numberOfTrailingZeros(complement);
                                complement &= complement - 1;
                                int v = last[b];
                                if (v < newMin) {
                                    newMin = v;
                                    cnt = 1;
                                } else if (v == newMin) {
                                    cnt++;
                                }
                            }
                            curMin = newMin;
                            minCnt = cnt;
                        }
                    }
                    if (curMin >= 0) answer += curMin + 1L;
                }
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
