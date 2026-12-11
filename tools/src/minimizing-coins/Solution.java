import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl(), x = (int) nl();
        int[] c = new int[n];
        for (int i = 0; i < n; i++) c[i] = (int) nl();
        int INF = Integer.MAX_VALUE / 2;
        int[] best = new int[x + 1];
        Arrays.fill(best, INF);
        best[0] = 0;
        // coin-outer order: unbounded knapsack
        for (int coin : c) {
            for (int s = coin; s <= x; s++) {
                if (best[s - coin] + 1 < best[s]) best[s] = best[s - coin] + 1;
            }
        }
        System.out.println(best[x] >= INF ? -1 : best[x]);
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
