import java.io.*;

/** Reference solution: Number of Subset Xors (CSES 3211). Answer is 2^rank. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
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
        System.out.println(1L << rank);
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
