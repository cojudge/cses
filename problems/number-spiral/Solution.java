import java.io.*;
import java.util.*;

/** Reference solution: Number Spiral (CSES 1071). */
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
        int t = nextInt();
        StringBuilder sb = new StringBuilder();
        while (t-- > 0) {
            long y = nextLong(), x = nextLong();
            long z = Math.max(y, x), v;
            if (z % 2 == 0) v = (y == z) ? z * z - x + 1 : (z - 1) * (z - 1) + y;
            else v = (x == z) ? z * z - y + 1 : (z - 1) * (z - 1) + x;
            sb.append(v).append('\n');
        }
        System.out.print(sb);
    }
}
