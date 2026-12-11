import java.io.*;

/** Reference solution: Permutation Inversions (CSES 2229). */
public class Main {
    static final int MOD = 1000000007;

    static int addMod(int a, int b) {
        int s = a + b;
        return s >= MOD ? s - MOD : s;
    }

    static int subMod(int a, int b) {
        int s = a - b;
        return s < 0 ? s + MOD : s;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int k = nextInt(in);

        // dpPrev[j] = number of permutations of the numbers inserted so
        // far with j inversions. Inserting the next largest number
        // creates t = 0..i-1 new inversions depending on how many
        // existing elements end up after it.
        int[] dpPrev = new int[k + 1];
        dpPrev[0] = 1;
        int prevMax = 0;
        for (int i = 1; i <= n; i++) {
            int currMax = Math.min(k, prevMax + i - 1);
            // Prefix sums of dpPrev, capped at prevMax.
            int[] pref = new int[k + 1];
            int running = 0;
            for (int j = 0; j <= k; j++) {
                if (j <= prevMax) running = addMod(running, dpPrev[j]);
                pref[j] = running;
            }
            int[] dpCurr = new int[k + 1];
            for (int j = 0; j <= currMax; j++) {
                int hi = Math.min(j, prevMax);
                int lo = j - (i - 1);
                if (lo < 0) lo = 0;
                int value = pref[hi];
                if (lo > 0) value = subMod(value, pref[lo - 1]);
                dpCurr[j] = value;
            }
            dpPrev = dpCurr;
            prevMax = currMax;
        }
        System.out.println(dpPrev[k]);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
