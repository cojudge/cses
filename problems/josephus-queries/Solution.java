import java.io.*;
import java.util.*;

/** Reference solution: Josephus Queries (CSES 2164). Halving recursion written with an explicit stack. */
public class Main {
    public static void main(String[] args) throws IOException {
        int q = nextInt();
        long[] sizes = new long[40];
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            long n = nextInt(), k = nextInt();
            int depth = 0;
            long ans;
            while (true) {
                if (n == 1) { ans = 1; break; }
                if (k <= n / 2) { ans = 2 * k; break; }
                sizes[depth++] = n;
                k -= n / 2;
                n = (n + 1) / 2;
            }
            // map the answer back through every halving step
            while (depth > 0) {
                long m = sizes[--depth];
                if (m % 2 == 0) ans = 2 * ans - 1;           // survivors 1, 3, 5, ...; next removal starts at 3
                else ans = ans == 1 ? m : 2 * ans - 3;       // survivors m, 1, 3, ...; m is skipped first
            }
            sb.append(ans).append('\n');
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
