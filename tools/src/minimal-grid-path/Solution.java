import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl();
        char[][] g = new char[n][];
        for (int i = 0; i < n; i++) g[i] = word().toCharArray();
        StringBuilder sb = new StringBuilder();
        sb.append(g[0][0]);
        // alive[r] on the current diagonal d = r + c
        boolean[] alive = new boolean[n];
        alive[0] = true;
        for (int d = 1; d <= 2 * n - 2; d++) {
            char best = 'Z' + 1;
            int lo = Math.max(0, d - (n - 1)), hi = Math.min(n - 1, d);
            // square (r, d - r) is reachable from (r, d-1-r) [alive[r]] or (r-1, d-r) [alive[r-1]]
            for (int r = lo; r <= hi; r++) {
                boolean reach = alive[r] && (d - 1 - r) >= 0 && (d - 1 - r) <= n - 1
                        || (r > 0 && alive[r - 1] && (d - r) <= n - 1 && (d - r) >= 0);
                if (reach && g[r][d - r] < best) best = g[r][d - r];
            }
            boolean[] nalive = new boolean[n];
            for (int r = lo; r <= hi; r++) {
                boolean reach = alive[r] && (d - 1 - r) >= 0 && (d - 1 - r) <= n - 1
                        || (r > 0 && alive[r - 1] && (d - r) <= n - 1 && (d - r) >= 0);
                if (reach && g[r][d - r] == best) nalive[r] = true;
            }
            alive = nalive;
            sb.append(best);
        }
        System.out.println(sb);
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
