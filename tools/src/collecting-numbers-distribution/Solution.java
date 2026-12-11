import java.io.*;

/** Reference solution: Collecting Numbers Distribution (CSES 3157). Eulerian numbers, rolling row. */
public class Main {
    static final long MOD = 1_000_000_007L;

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        // e[d] = permutations of current size m with d descents
        long[] e = new long[n + 1], ne = new long[n + 1];
        e[0] = 1;
        for (int m = 2; m <= n; m++) {
            for (int d = 0; d < m; d++) {
                long v = (d + 1) * e[d] % MOD;
                if (d > 0) v += (m - d) * e[d - 1] % MOD;
                ne[d] = v % MOD;
            }
            long[] t = e; e = ne; ne = t;
        }
        StringBuilder sb = new StringBuilder();
        for (int k = 1; k <= n; k++) sb.append(e[k - 1]).append('\n');
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
