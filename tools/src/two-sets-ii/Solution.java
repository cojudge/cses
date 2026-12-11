import java.io.*;
import java.util.*;

public class Main {
    static final long MOD = 1_000_000_007L;

    public static void main(String[] args) throws IOException {
        int n = (int) nl();
        int total = n * (n + 1) / 2;
        if (total % 2 == 1) { System.out.println(0); return; }
        int half = total / 2;
        // count subsets of {1..n} with sum half, then halve (unordered pair of sets)
        long[] dp = new long[half + 1];
        dp[0] = 1;
        for (int v = 1; v <= n; v++)
            for (int s = half; s >= v; s--) dp[s] = (dp[s] + dp[s - v]) % MOD;
        long inv2 = (MOD + 1) / 2;
        System.out.println(dp[half] * inv2 % MOD);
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
