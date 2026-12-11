import java.io.*;

/**
 * Reference solution: Distinct Sums Grid (CSES 3424).
 * n <= 3 is impossible (exhaustive check). Otherwise fill values along anti-diagonals and repair the
 * remaining equal sums by swaps that never increase the number of collisions (xorshift, fixed seed).
 * This deterministic procedure was checked to terminate with a valid grid for every n in 4..1000.
 */
public class Main {
    static int n;
    static long[] R, C;
    static int[] cnt;
    static long coll;

    static void add(long s, int d) {
        if (d > 0) { if (cnt[(int) s] >= 1) coll++; cnt[(int) s]++; }
        else { cnt[(int) s]--; if (cnt[(int) s] >= 1) coll--; }
    }

    static void shift(int ai, int aj, int bi, int bj, long d) {
        if (ai != bi) { add(R[ai], -1); R[ai] += d; add(R[ai], 1); add(R[bi], -1); R[bi] -= d; add(R[bi], 1); }
        if (aj != bj) { add(C[aj], -1); C[aj] += d; add(C[aj], 1); add(C[bj], -1); C[bj] -= d; add(C[bj], 1); }
    }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        if (n <= 3) { System.out.println("IMPOSSIBLE"); return; }
        int[] g = new int[n * n];
        int rank = 0;
        for (int d = 0; d <= 2 * n - 2; d++)
            for (int i = Math.max(0, d - n + 1); i <= Math.min(d, n - 1); i++)
                g[i * n + (d - i)] = rank++ / n + 1;
        R = new long[n]; C = new long[n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { R[i] += g[i * n + j]; C[j] += g[i * n + j]; }
        cnt = new int[n * n + 1];
        for (int i = 0; i < n; i++) { add(R[i], 1); add(C[i], 1); }
        long st = 88172645463325252L;
        while (coll > 0) {
            st ^= st << 7; st ^= st >>> 9; int a = (int) Long.remainderUnsigned(st, (long) n * n);
            st ^= st << 7; st ^= st >>> 9; int b = (int) Long.remainderUnsigned(st, (long) n * n);
            if (g[a] == g[b]) continue;
            int ai = a / n, aj = a % n, bi = b / n, bj = b % n;
            long d = g[b] - g[a], before = coll;
            shift(ai, aj, bi, bj, d);
            if (coll <= before) { int t = g[a]; g[a] = g[b]; g[b] = t; }
            else shift(ai, aj, bi, bj, -d);
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) { if (j > 0) sb.append(' '); sb.append(g[i * n + j]); }
            sb.append('\n');
        }
        PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
        out.print(sb);
        out.flush();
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
