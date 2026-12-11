import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl(), x = (int) nl();
        int[] h = new int[n], s = new int[n];
        for (int i = 0; i < n; i++) h[i] = (int) nl();
        for (int i = 0; i < n; i++) s[i] = (int) nl();
        // dp[i][b] kept as two rows: before and after considering book i
        int[] prev = new int[x + 1];
        int[] cur = new int[x + 1];
        for (int i = 0; i < n; i++) {
            for (int b = 0; b <= x; b++) {
                int v = prev[b];
                if (b >= h[i]) v = Math.max(v, prev[b - h[i]] + s[i]);
                cur[b] = v;
            }
            int[] t = prev; prev = cur; cur = t;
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
