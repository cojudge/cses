import java.io.*;
import java.util.*;

/** Reference solution: Digit Queries (CSES 2431). */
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
        int q = nextInt();
        StringBuilder sb = new StringBuilder();
        while (q-- > 0) {
            long k = nextLong();
            long len = 1, count = 9, start = 1;
            // k <= 10^18 always lands within the 17-digit block, and
            // 17 * 9 * 10^16 still fits in a long, so this cannot overflow.
            while (k > len * count) {
                k -= len * count;
                len++;
                count *= 10;
                start *= 10;
            }
            long num = start + (k - 1) / len;
            sb.append(Long.toString(num).charAt((int) ((k - 1) % len))).append('\n');
        }
        System.out.print(sb);
    }
}
