import java.io.*;
import java.util.Locale;

/** Reference solution: Candy Lottery (CSES 1727). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int k = nextInt(in);

        // E[max] = sum_{m=1..k} P(max >= m), and the maximum is at most
        // m-1 exactly when all n children get at most m-1 candies.
        double expected = 0.0;
        for (int m = 1; m <= k; m++) {
            expected += 1.0 - Math.pow((double) (m - 1) / k, n);
        }
        System.out.printf(Locale.US, "%.6f%n", expected);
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
