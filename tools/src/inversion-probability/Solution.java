import java.io.*;
import java.util.Locale;

/** Reference solution: Inversion Probability (CSES 1728). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] r = new int[n];
        for (int i = 0; i < n; i++) r[i] = nextInt(in);

        // Linearity of expectation: add P(x_i > x_j) over all pairs i < j.
        double expected = 0.0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                long favourable = 0;
                for (int v = 1; v <= r[j]; v++) {
                    if (v < r[i]) favourable += r[i] - v;
                }
                expected += (double) favourable / ((double) r[i] * r[j]);
            }
        }
        System.out.printf(Locale.US, "%.6f%n", expected);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int res = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return res;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { res = res * 10 + (b - '0'); b = in.read(); }
        return res;
    }
}
