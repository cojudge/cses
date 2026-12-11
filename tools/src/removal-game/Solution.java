import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl();
        long[] x = new long[n];
        long[] pre = new long[n + 1];
        for (int i = 0; i < n; i++) { x[i] = nl(); pre[i + 1] = pre[i] + x[i]; }
        // f[l] = best score for the player to move on [l, l+len-1]
        long[] f = new long[n];
        for (int i = 0; i < n; i++) f[i] = x[i];
        for (int len = 2; len <= n; len++) {
            for (int l = 0; l + len <= n; l++) {
                int r = l + len - 1;
                long sum = pre[r + 1] - pre[l];
                // opponent then gets f(...) of what remains; I keep the rest of the sum
                f[l] = sum - Math.min(f[l], f[l + 1]);
            }
        }
        System.out.println(f[0]);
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
