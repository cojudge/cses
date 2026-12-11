import java.io.*;

/** Reference solution: Christmas Party (CSES 1717). Derangements. */
public class Main {
    static final long MOD = 1000000007L;

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        if (n == 0) {
            System.out.println(1);
            return;
        }
        long prev2 = 1; // D[0]
        long prev1 = 0; // D[1]
        if (n == 1) {
            System.out.println(0);
            return;
        }
        for (int k = 2; k <= n; k++) {
            long cur = (k - 1) * ((prev1 + prev2) % MOD) % MOD;
            prev2 = prev1;
            prev1 = cur;
        }
        System.out.println(prev1);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
