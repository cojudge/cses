import java.io.*;

/** Reference solution: Signal Processing (CSES 2113). Two-mod NTT + CRT. */
public class Main {
    static final int MOD1 = 998244353;
    static final int MOD2 = 1004535809;

    static int modPow(long a, long e, int mod) {
        long r = 1;
        while (e > 0) {
            if ((e & 1) == 1) r = r * a % mod;
            a = a * a % mod;
            e >>= 1;
        }
        return (int) r;
    }

    static void ntt(int[] a, boolean invert, int mod) {
        int n = a.length;
        for (int i = 1, j = 0; i < n; i++) {
            int bit = n >> 1;
            for (; (j & bit) != 0; bit >>= 1) j ^= bit;
            j ^= bit;
            if (i < j) {
                int t = a[i];
                a[i] = a[j];
                a[j] = t;
            }
        }
        for (int len = 2; len <= n; len <<= 1) {
            int wlen = modPow(3, (mod - 1L) / len, mod);
            if (invert) wlen = modPow(wlen, mod - 2L, mod);
            for (int i = 0; i < n; i += len) {
                long w = 1;
                for (int j = 0; j < len / 2; j++) {
                    int u = a[i + j];
                    int v = (int) (a[i + j + len / 2] * w % mod);
                    int x = u + v;
                    if (x >= mod) x -= mod;
                    a[i + j] = x;
                    int y = u - v;
                    if (y < 0) y += mod;
                    a[i + j + len / 2] = y;
                    w = w * wlen % mod;
                }
            }
        }
        if (invert) {
            long nInv = modPow(n, mod - 2L, mod);
            for (int i = 0; i < n; i++) a[i] = (int) (a[i] * nInv % mod);
        }
    }

    static int[] convolutionMod(int[] a, int[] b, int mod) {
        int need = a.length + b.length - 1;
        int n = 1;
        while (n < need) n <<= 1;
        int[] fa = new int[n];
        int[] fb = new int[n];
        System.arraycopy(a, 0, fa, 0, a.length);
        System.arraycopy(b, 0, fb, 0, b.length);
        ntt(fa, false, mod);
        ntt(fb, false, mod);
        for (int i = 0; i < n; i++) fa[i] = (int) ((long) fa[i] * fb[i] % mod);
        ntt(fa, true, mod);
        int[] out = new int[need];
        System.arraycopy(fa, 0, out, 0, need);
        return out;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int[] a = new int[n];
        int[] b = new int[m];
        for (int i = 0; i < n; i++) a[i] = in.nextInt();
        for (int i = 0; i < m; i++) b[i] = in.nextInt();
        int[] revB = new int[m];
        for (int i = 0; i < m; i++) revB[i] = b[m - 1 - i];

        // Sliding-mask sums are the convolution of a with the reversed
        // mask. Coefficients reach 2 * 10^9, beyond one NTT prime, so
        // two primes are combined with CRT.
        int[] c1 = convolutionMod(a, revB, MOD1);
        int[] c2 = convolutionMod(a, revB, MOD2);
        long invP1 = modPow(MOD1, MOD2 - 2L, MOD2);

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < c1.length; i++) {
            if (i > 0) sb.append(' ');
            long r1 = c1[i], r2 = c2[i];
            long t = (r2 - r1) % MOD2;
            if (t < 0) t += MOD2;
            t = t * invP1 % MOD2;
            sb.append(r1 + (long) MOD1 * t);
        }
        sb.append('\n');
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
