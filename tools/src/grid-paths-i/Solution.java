import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl();
        final int MOD = 1_000_000_007;
        int[] row = new int[n];
        for (int i = 0; i < n; i++) {
            String s = word();
            for (int j = 0; j < n; j++) {
                if (s.charAt(j) == '*') row[j] = 0;
                else if (i == 0 && j == 0) row[j] = 1;
                else {
                    int up = row[j];                  // value from the previous row
                    int left = j > 0 ? row[j - 1] : 0;
                    row[j] = (up + left) % MOD;
                }
            }
        }
        System.out.println(row[n - 1]);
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
