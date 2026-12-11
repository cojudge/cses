import java.io.*;

/** Reference solution: Xor Pyramid Diagonal (CSES 3194). Subset xor transform (Lucas parity). */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int size = 1;
        while (size < n) size <<= 1;
        int[] f = new int[size];
        for (int i = 0; i < n; i++) f[i] = nextInt();
        for (int bit = 1; bit < size; bit <<= 1)
            for (int m = 0; m < size; m++)
                if ((m & bit) != 0) f[m] ^= f[m ^ bit];
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) { if (i > 0) sb.append(' '); sb.append(f[i]); }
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
