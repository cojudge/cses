import java.io.*;
import java.util.*;

/** Reference solution: Permutation Rounds (CSES 3398). LCM of cycle lengths via max prime exponents. */
public class Main {
    public static void main(String[] args) throws IOException {
        final long MOD = 1_000_000_007L;
        int n = nextInt();
        int[] p = new int[n + 1];
        for (int i = 1; i <= n; i++) p[i] = nextInt();
        boolean[] seen = new boolean[n + 1];
        int[] best = new int[n + 1]; // best[prime] = highest exponent seen
        for (int s = 1; s <= n; s++) {
            if (seen[s]) continue;
            int len = 0;
            for (int v = s; !seen[v]; v = p[v]) { seen[v] = true; len++; }
            for (int d = 2; (long) d * d <= len; d++) {
                int e = 0;
                while (len % d == 0) { len /= d; e++; }
                if (e > best[d]) best[d] = e;
            }
            if (len > 1 && best[len] < 1) best[len] = 1;
        }
        long ans = 1;
        for (int q = 2; q <= n; q++) for (int e = 0; e < best[q]; e++) ans = ans * q % MOD;
        System.out.println(ans);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
