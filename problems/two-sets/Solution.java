import java.io.*;
import java.util.*;

/** Reference solution: Two Sets (CSES 1092). */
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
        long total = (long) n * (n + 1) / 2;
        if (total % 2 != 0) { System.out.println("NO"); return; }
        long target = total / 2;
        boolean[] first = new boolean[n + 1];
        int cnt = 0;
        for (int x = n; x >= 1; x--) {
            if (x <= target) { first[x] = true; target -= x; cnt++; }
        }
        StringBuilder a = new StringBuilder(), b = new StringBuilder();
        for (int x = 1; x <= n; x++) (first[x] ? a : b).append(x).append(' ');
        PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
        out.println("YES");
        out.println(cnt);
        out.println(a.toString().trim());
        out.println(n - cnt);
        out.println(b.toString().trim());
        out.flush();
    }
}
