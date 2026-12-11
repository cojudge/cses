import java.io.*;
import java.math.BigInteger;

/** Reference solution: Point Location Test (CSES 2189). Cross-product sign. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int t = in.nextInt();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < t; i++) {
            long x1 = in.nextLong(), y1 = in.nextLong();
            long x2 = in.nextLong(), y2 = in.nextLong();
            long x3 = in.nextLong(), y3 = in.nextLong();
            // Cross product (p2 - p1) x (p3 - p1); with coordinates up to
            // 10^9 it needs more than 32 bits, so compute it exactly.
            BigInteger cross = BigInteger.valueOf(x2 - x1).multiply(BigInteger.valueOf(y3 - y1))
                    .subtract(BigInteger.valueOf(y2 - y1).multiply(BigInteger.valueOf(x3 - x1)));
            int sign = cross.signum();
            sb.append(sign > 0 ? "LEFT\n" : sign < 0 ? "RIGHT\n" : "TOUCH\n");
        }
        System.out.print(sb);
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
