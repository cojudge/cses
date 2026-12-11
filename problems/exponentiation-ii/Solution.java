import java.io.*;

/** Reference solution: Exponentiation II (CSES 1712). */
public class Main {
    static final long MOD = 1000000007L;

    static long powMod(long base, long exp, long mod) {
        long result = 1 % mod;
        base %= mod;
        while (exp > 0) {
            if ((exp & 1L) != 0) result = result * base % mod;
            base = base * base % mod;
            exp >>= 1;
        }
        return result;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            long a = nextInt(in), b = nextInt(in), c = nextInt(in);
            long ans;
            if (a % MOD == 0) {
                // a^(b^c): this is 1 only when the exponent b^c is 0,
                // i.e. b == 0 and c > 0 (with 0^0 = 1). Otherwise 0.
                ans = (b == 0 && c > 0) ? 1 : 0;
            } else {
                // Fermat: a and MOD are coprime, so the exponent may be
                // reduced modulo MOD-1.
                long exp = powMod(b, c, MOD - 1);
                ans = powMod(a, exp, MOD);
            }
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
