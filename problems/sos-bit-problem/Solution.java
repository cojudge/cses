import java.io.*;

/** Reference solution: SOS Bit Problem (CSES 1654). Subset and superset sums over 2^20 masks. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        final int B = 20, S = 1 << B, FULL = S - 1;
        int[] x = new int[n];
        int[] sub = new int[S], sup = new int[S];
        for (int i = 0; i < n; i++) { x[i] = nextInt(); sub[x[i]]++; sup[x[i]]++; }
        for (int b = 0; b < B; b++) {
            int bit = 1 << b;
            for (int m = 0; m < S; m++) {
                if ((m & bit) != 0) sub[m] += sub[m ^ bit];
                else sup[m] += sup[m | bit];
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            int v = x[i];
            sb.append(sub[v]).append(' ').append(sup[v]).append(' ').append(n - sub[FULL ^ v]).append('\n');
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
