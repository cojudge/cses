import java.io.*;
import java.util.*;

/** Reference solution: Apple Division (CSES 1623). */
public class Main {

    // Fast input: tokens separated by whitespace.
    static final DataInputStream IN = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static int peek() throws IOException { return IN.read(); }
    static String next() throws IOException {
        int b = IN.read();
        while (b != -1 && b <= ' ') b = IN.read();
        StringBuilder sb = new StringBuilder();
        while (b > ' ') { sb.append((char) b); b = IN.read(); }
        return sb.toString();
    }
    static long nextLong() throws IOException {
        int b = IN.read();
        while (b != '-' && (b < '0' || b > '9')) b = IN.read();
        boolean neg = b == '-';
        if (neg) b = IN.read();
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = IN.read(); }
        return neg ? -r : r;
    }
    static int nextInt() throws IOException { return (int) nextLong(); }

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[] p = new long[n];
        long total = 0;
        for (int i = 0; i < n; i++) { p[i] = nextLong(); total += p[i]; }
        long best = Long.MAX_VALUE;
        for (int mask = 0; mask < (1 << n); mask++) {
            long s = 0;
            for (int i = 0; i < n; i++) if ((mask >> i & 1) != 0) s += p[i];
            best = Math.min(best, Math.abs(total - 2 * s));
        }
        System.out.println(best);
    }
}
