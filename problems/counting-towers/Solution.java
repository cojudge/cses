import java.io.*;
import java.util.*;

public class Main {
    static final long MOD = 1_000_000_007L;

    // 2x2 matrix helpers
    static long[][] mul(long[][] a, long[][] b) {
        long[][] r = new long[2][2];
        for (int i = 0; i < 2; i++)
            for (int j = 0; j < 2; j++) {
                long s = 0;
                for (int k = 0; k < 2; k++) s += a[i][k] * b[k][j] % MOD;
                r[i][j] = s % MOD;
            }
        return r;
    }

    public static void main(String[] args) throws IOException {
        int t = (int) nl();
        StringBuilder sb = new StringBuilder();
        long[][] step = {{2, 1}, {1, 4}};
        while (t-- > 0) {
            long e = nl() - 1;
            long[][] result = {{1, 0}, {0, 1}};
            long[][] base = step;
            while (e > 0) {
                if ((e & 1) == 1) result = mul(result, base);
                base = mul(base, base);
                e >>= 1;
            }
            // vector (wide, split) at height 1 is (1, 1)
            long wide = (result[0][0] + result[0][1]) % MOD;
            long split = (result[1][0] + result[1][1]) % MOD;
            sb.append((wide + split) % MOD).append('\n');
        }
        System.out.print(sb);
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
