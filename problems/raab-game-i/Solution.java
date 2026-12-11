import java.io.*;
import java.util.*;

/** Reference solution: Raab Game I (CSES 3399). */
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
            int n = nextInt(), a = nextInt(), b = nextInt();
            if (a + b > n || (a == 0) != (b == 0)) { sb.append("NO\n"); continue; }
            int k = a + b;
            sb.append("YES\n");
            for (int i = 1; i <= n; i++) sb.append(i).append(i == n ? '\n' : ' ');
            for (int i = 1; i <= n; i++) {
                int v = i > k ? i : (i <= b ? i + a : i - b);
                sb.append(v).append(i == n ? '\n' : ' ');
            }
        }
        System.out.print(sb);
    }
}
