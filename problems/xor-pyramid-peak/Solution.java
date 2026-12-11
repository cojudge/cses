import java.io.*;

/** Reference solution: Xor Pyramid Peak (CSES 2419). Halving trick: repeatedly fold by the highest bit of the row distance. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = nextInt();
        // Going up 2^b rows maps row x to y[t] = x[t] ^ x[t + 2^b].
        int len = n, d = n - 1;
        for (int b = 17; b >= 0; b--) {
            if (((d >> b) & 1) == 0) continue;
            int s = 1 << b;
            len -= s;
            for (int t = 0; t < len; t++) a[t] ^= a[t + s];
        }
        System.out.println(a[0]);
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
