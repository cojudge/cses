import java.io.*;

/** Reference solution: Binomial Coefficients (CSES 1079). */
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
        int[] a = new int[n];
        int[] b = new int[n];
        int maxA = 0;
        for (int i = 0; i < n; i++) {
            a[i] = nextInt(in);
            b[i] = nextInt(in);
            if (a[i] > maxA) maxA = a[i];
        }
        long[] fact = new long[maxA + 1];
        fact[0] = 1;
        for (int i = 1; i <= maxA; i++) fact[i] = fact[i - 1] * i % MOD;
        long[] invFact = new long[maxA + 1];
        invFact[maxA] = powMod(fact[maxA], MOD - 2);
        for (int i = maxA; i > 0; i--) invFact[i - 1] = invFact[i] * i % MOD;

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            long ans = fact[a[i]];
            ans = ans * invFact[b[i]] % MOD;
            ans = ans * invFact[a[i] - b[i]] % MOD;
            sb.append(ans).append('\n');
        }
        System.out.print(sb);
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
