import java.io.*;
import java.math.BigInteger;

/** Reference solution: Polygon Lattice Points (CSES 2193). Pick's theorem. */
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

        BigInteger doubled = BigInteger.ZERO;  // |shoelace sum| = 2 * area
        long boundary = 0;                     // B in Pick's theorem
        for (int i = 0; i < n; i++) {
            int j = (i + 1) % n;
            doubled = doubled
                    .add(BigInteger.valueOf(xs[i]).multiply(BigInteger.valueOf(ys[j])))
                    .subtract(BigInteger.valueOf(xs[j]).multiply(BigInteger.valueOf(ys[i])));
            boundary += gcd(Math.abs(xs[j] - xs[i]), Math.abs(ys[j] - ys[i]));
        }
        doubled = doubled.abs();

        // Pick: area = I + B / 2 - 1  =>  I = (2 * area - B) / 2 + 1.
        BigInteger interior = doubled.subtract(BigInteger.valueOf(boundary))
                .divide(BigInteger.TWO)
                .add(BigInteger.ONE);
        System.out.print(interior + " " + boundary + "\n");
    }

    static long gcd(long a, long b) {
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return a;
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
