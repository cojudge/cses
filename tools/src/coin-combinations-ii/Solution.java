import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl(), x = (int) nl();
        long[] c = new long[n];
        for (int i = 0; i < n; i++) c[i] = nl();
        final long MOD = 1_000_000_007L;
        // dp[i][s] with a rolling row: row i uses only the first i coin types
        long[] prev = new long[x + 1];
        prev[0] = 1;
        for (int i = 0; i < n; i++) {
            long[] cur = new long[x + 1];
            int ci = (int) c[i];
            for (int s = 0; s <= x; s++) {
                long v = prev[s];
                if (s >= ci) v += cur[s - ci];
                cur[s] = v % MOD;
            }
            prev = cur;
        }
        System.out.println(prev[x]);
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
