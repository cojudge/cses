import java.io.*;

/** Reference solution: K Subset Xors (CSES 3192). Reduced xor basis + multiplicity 2^(n-r). */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), k = nextInt();
        int[] basis = new int[30];
        int rank = 0;
        for (int i = 0; i < n; i++) {
            int x = nextInt();
            for (int b = 29; b >= 0 && x != 0; b--) {
                if (((x >> b) & 1) == 0) continue;
                if (basis[b] == 0) { basis[b] = x; x = 0; rank++; }
                else x ^= basis[b];
            }
        }
        // Reduced row echelon form: clear each leading bit from all other vectors.
        for (int b = 0; b < 30; b++) {
            if (basis[b] == 0) continue;
            for (int c = b + 1; c < 30; c++)
                if (basis[c] != 0 && ((basis[c] >> b) & 1) == 1) basis[c] ^= basis[b];
        }
        int[] vec = new int[rank];
        int r = 0;
        for (int b = 0; b < 30; b++) if (basis[b] != 0) vec[r++] = basis[b];
        int shift = Math.min(n - rank, 30);
        StringBuilder sb = new StringBuilder();
        for (int idx = 0; idx < k; idx++) {
            long j = shift >= 30 ? 0 : ((long) idx >> shift);
            int v = 0;
            for (int t = 0; t < rank && (j >> t) != 0; t++) if (((j >> t) & 1) == 1) v ^= vec[t];
            if (idx > 0) sb.append(' ');
            sb.append(v);
        }
        sb.append('\n');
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
