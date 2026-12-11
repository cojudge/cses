import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int a = (int) nl(), b = (int) nl();
        int[][] f = new int[a + 1][b + 1];
        for (int h = 1; h <= a; h++) {
            for (int w = 1; w <= b; w++) {
                if (h == w) { f[h][w] = 0; continue; }
                int best = Integer.MAX_VALUE;
                // by symmetry only cut positions up to half need to be tried
                for (int c = 1; c <= h / 2; c++) best = Math.min(best, f[c][w] + f[h - c][w] + 1);
                for (int c = 1; c <= w / 2; c++) best = Math.min(best, f[h][c] + f[h][w - c] + 1);
                f[h][w] = best;
            }
        }
        System.out.println(f[a][b]);
    }

    static InputStream is = System.in;
    static byte[] buf = new byte[1 << 16];
    static int len = 0, ptr = 0;

    static int rd() throws IOException {
        if (ptr == len) { len = is.read(buf, 0, buf.length); ptr = 0; if (len <= 0) return -1; }
        return buf[ptr++];
    }

    static long nl() throws IOException {
        int b = rd();
        while (b != '-' && (b < '0' || b > '9')) b = rd();
        boolean neg = false;
        if (b == '-') { neg = true; b = rd(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = rd(); }
        return neg ? -r : r;
    }

    static String word() throws IOException {
        int b = rd();
        while (b <= ' ') b = rd();
        StringBuilder sb = new StringBuilder();
        while (b > ' ') { sb.append((char) b); b = rd(); }
        return sb.toString();
    }
}
