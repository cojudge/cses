import java.io.*;
import java.util.*;

/** Reference solution: Tower of Hanoi (CSES 2165). */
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

    static StringBuilder sb = new StringBuilder();
    static void move(int k, int from, int via, int to) {
        if (k == 0) return;
        move(k - 1, from, to, via);
        sb.append(from).append(' ').append(to).append('\n');
        move(k - 1, via, from, to);
    }
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        move(n, 1, 2, 3);
        System.out.print(((1 << n) - 1) + "\n" + sb);
    }
}
