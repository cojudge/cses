import java.io.*;
import java.math.BigInteger;

/** Reference solution: Polygon Area (CSES 2191). Shoelace, doubled area. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long[] xs = new long[n];
        long[] ys = new long[n];
        for (int i = 0; i < n; i++) {
            xs[i] = in.nextLong();
            ys[i] = in.nextLong();
        }
        BigInteger doubled = BigInteger.ZERO;
        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n;
            doubled = doubled
                    .add(BigInteger.valueOf(xs[i]).multiply(BigInteger.valueOf(ys[j])))
                    .subtract(BigInteger.valueOf(xs[j]).multiply(BigInteger.valueOf(ys[i])));
        }
        System.out.print(doubled.abs() + "\n");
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
