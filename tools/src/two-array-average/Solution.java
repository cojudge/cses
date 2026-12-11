import java.io.*;

/** Reference solution: Two Array Average (CSES 3361). Parametric search. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long[] pa = new long[n + 1];
        long[] pb = new long[n + 1];
        for (int i = 1; i <= n; i++) pa[i] = pa[i - 1] + in.nextLong();
        for (int i = 1; i <= n; i++) pb[i] = pb[i - 1] + in.nextLong();

        // For candidate average lam, best achievable excess over lam is
        // max_i(pa[i]-lam*i) + max_j(pb[j]-lam*j); feasible iff >= 0.
        double lo = 0.0, hi = 2e9;
        int bestI = 1, bestJ = 1;
        for (int iter = 0; iter < 80; iter++) {
            double lam = (lo + hi) / 2;
            double bestA = -1e300, bestB = -1e300;
            int bi = 1, bj = 1;
            for (int i = 1; i <= n; i++) {
                double v = pa[i] - lam * i;
                if (v > bestA) {
                    bestA = v;
                    bi = i;
                }
            }
            for (int j = 1; j <= n; j++) {
                double v = pb[j] - lam * j;
                if (v > bestB) {
                    bestB = v;
                    bj = j;
                }
            }
            if (bestA + bestB >= 0) {
                lo = lam;
                bestI = bi;
                bestJ = bj;
            } else {
                hi = lam;
            }
        }
        System.out.print(bestI + " " + bestJ + "\n");
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
