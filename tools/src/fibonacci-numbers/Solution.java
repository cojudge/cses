import java.io.*;

/** Reference solution: Fibonacci Numbers (CSES 1722). Fast doubling. */
public class Main {
    static final long MOD = 1000000007L;

    // Returns {F[k], F[k+1]} modulo MOD. Depth is about log2(k) <= 60.
    static long[] fibPair(long k) {
        if (k == 0) return new long[]{0, 1};
        long[] half = fibPair(k >> 1);
        long a = half[0]; // F[k/2]
        long b = half[1]; // F[k/2 + 1]
        long c = a * ((2 * b % MOD - a + MOD) % MOD) % MOD; // F[2k]
        long d = (a * a % MOD + b * b % MOD) % MOD;          // F[2k+1]
        if ((k & 1L) == 0) return new long[]{c, d};
        return new long[]{d, (c + d) % MOD};
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long n = nextLong(in);
        System.out.println(fibPair(n)[0]);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
