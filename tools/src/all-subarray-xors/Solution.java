import java.io.*;

/** Reference solution: All Subarray Xors (CSES 3233). Xor convolution of prefix counts via FWHT. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int size = 1 << 20;
        long[] c = new long[size];
        int pref = 0;
        c[0] = 1;
        boolean zero = false;
        for (int i = 0; i < n; i++) {
            pref ^= nextInt();
            c[pref]++;
            if (c[pref] >= 2) zero = true;
        }
        fwht(c, false);
        for (int i = 0; i < size; i++) c[i] *= c[i];
        fwht(c, true);
        StringBuilder sb = new StringBuilder();
        int k = 0;
        if (zero) { sb.append(0); k++; }
        for (int v = 1; v < size; v++) if (c[v] > 0) { if (k > 0) sb.append(' '); sb.append(v); k++; }
        PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
        out.println(k);
        out.println(sb);
        out.flush();
    }

    static void fwht(long[] a, boolean inverse) {
        int n = a.length;
        for (int len = 1; len < n; len <<= 1)
            for (int i = 0; i < n; i += len << 1)
                for (int j = i; j < i + len; j++) {
                    long u = a[j], v = a[j + len];
                    a[j] = u + v; a[j + len] = u - v;
                }
        if (inverse) for (int i = 0; i < n; i++) a[i] /= n;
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
