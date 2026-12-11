import java.io.*;
import java.util.*;

/** Reference solution: Movie Festival (CSES 1629). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }

    public static void main(String[] args) throws IOException {
        int n = ni();
        long[] m = new long[n];
        for (int i = 0; i < n; i++) {
            long a = nl(), b = nl();
            m[i] = (b << 32) | a;     // sort by end time, then start
        }
        Arrays.sort(m);
        long lastEnd = 0;
        int cnt = 0;
        for (long v : m) {
            long a = v & 0xFFFFFFFFL, b = v >>> 32;
            if (a >= lastEnd) { cnt++; lastEnd = b; }
        }
        System.out.println(cnt);
    }
}
