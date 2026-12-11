import java.io.*;

/** Reference solution: Distributing Apples (CSES 1716). */
public class Main {
    static final long MOD = 1000000007L;

    static long powMod(long base, long exp) {
        long result = 1;
        base %= MOD;
        while (exp > 0) {
            if ((exp & 1L) != 0) result = result * base % MOD;
            base = base * base % MOD;
            exp >>= 1;
        }
        return result;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        int total = n + m - 1;
        long[] fact = new long[total + 1];
        fact[0] = 1;
        for (int i = 1; i <= total; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[total + 1];
        invFact[total] = powMod(fact[total], MOD - 2);
        for (int i = total; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        // Stars and bars: choose positions of the m apples among n+m-1 slots.
        long ans = fact[total] * invFact[m] % MOD * invFact[n - 1] % MOD;
        System.out.println(ans);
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
