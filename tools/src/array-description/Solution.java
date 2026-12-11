import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl(), m = (int) nl();
        final long MOD = 1_000_000_007L;
        long[][] dp = new long[2][m + 2];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            int x = (int) nl();
            int nxt = cur ^ 1;
            Arrays.fill(dp[nxt], 0);
            for (int v = 1; v <= m; v++) {
                if (x != 0 && x != v) continue;
                if (i == 0) dp[nxt][v] = 1;
                else dp[nxt][v] = (dp[cur][v - 1] + dp[cur][v] + dp[cur][v + 1]) % MOD;
            }
            cur = nxt;
        }
        long ans = 0;
        for (int v = 1; v <= m; v++) ans += dp[cur][v];
        System.out.println(ans % MOD);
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
