import java.io.*;

/** Reference solution: Xor Pyramid Row (CSES 3195). Climb n-k rows in power-of-two jumps. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), k = nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = nextInt();
        int len = n, d = n - k;
        for (int b = 0; b < 18; b++) {
            if (((d >> b) & 1) == 0) continue;
            int s = 1 << b;
            len -= s;
            for (int t = 0; t < len; t++) a[t] ^= a[t + s];
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < k; i++) { if (i > 0) sb.append(' '); sb.append(a[i]); }
        System.out.println(sb);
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
