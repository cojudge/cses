import java.io.*;
import java.util.*;

/** Reference solution: Permutations (CSES 1070). */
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
        if (n == 2 || n == 3) { System.out.println("NO SOLUTION"); return; }
        StringBuilder sb = new StringBuilder();
        for (int i = 2; i <= n; i += 2) sb.append(i).append(' ');
        for (int i = 1; i <= n; i += 2) sb.append(i).append(' ');
        System.out.println(sb.toString().trim());
    }
}
