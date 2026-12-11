import java.io.*;

/** Reference solution: Maximum Xor Subset (CSES 3191). Xor basis indexed by leading bit. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int[] basis = new int[30];
        for (int i = 0; i < n; i++) {
            int x = nextInt();
            for (int b = 29; b >= 0 && x != 0; b--) {
                if (((x >> b) & 1) == 0) continue;
                if (basis[b] == 0) { basis[b] = x; x = 0; }
                else x ^= basis[b];
            }
        }
        int best = 0;
        for (int b = 29; b >= 0; b--) if ((best ^ basis[b]) > best) best ^= basis[b];
        System.out.println(best);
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
