import java.io.*;
import java.math.BigInteger;
import java.util.*;

/** Reference solution: All Manhattan Distances (CSES 3411). Sorted contributions; exact sum in two 64-bit halves. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[] x = new long[n], y = new long[n];
        for (int i = 0; i < n; i++) { x[i] = nextLong(); y[i] = nextLong(); }
        BigInteger total = BigInteger.ZERO;
        for (long[] a : new long[][]{x, y}) {
            Arrays.sort(a);
            // sum_i a[i] * (2i - n + 1); each term fits in a long, accumulate in chunks to avoid overflow
            long chunk = 0;
            for (int i = 0; i < n; i++) {
                long term = a[i] * (2L * i - n + 1);   // |term| <= 1e9 * 2e5
                chunk += term;
                if ((i & 1023) == 1023) { total = total.add(BigInteger.valueOf(chunk)); chunk = 0; }
            }
            total = total.add(BigInteger.valueOf(chunk));
        }
        System.out.println(total);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    /** Reads a possibly negative integer. */
    static long nextLong() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
