import java.io.*;

/** Reference solution: One Bit Positions (CSES 2112). Autocorrelation via NTT. */
public class Main {
    static final int MOD = 998244353;
    static final int PRIMITIVE_ROOT = 3;

    static int modPow(long a, long e) {
        long r = 1;
        while (e > 0) {
            if ((e & 1) == 1) r = r * a % MOD;
            a = a * a % MOD;
            e >>= 1;
        }
        return (int) r;
    }

    static void ntt(int[] a, boolean invert) {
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
            int wlen = modPow(PRIMITIVE_ROOT, (MOD - 1L) / len);
            if (invert) wlen = modPow(wlen, MOD - 2L);
            for (int i = 0; i < n; i += len) {
                long w = 1;
                for (int j = 0; j < len / 2; j++) {
                    int u = a[i + j];
                    int v = (int) (a[i + j + len / 2] * w % MOD);
                    int x = u + v;
                    if (x >= MOD) x -= MOD;
                    a[i + j] = x;
                    int y = u - v;
                    if (y < 0) y += MOD;
                    a[i + j + len / 2] = y;
                    w = w * wlen % MOD;
                }
            }
        }
        if (invert) {
            long nInv = modPow(n, MOD - 2L);
            for (int i = 0; i < n; i++) a[i] = (int) (a[i] * nInv % MOD);
        }
    }

    static int[] convolution(int[] a, int[] b) {
        int need = a.length + b.length - 1;
        int n = 1;
        while (n < need) n <<= 1;
        int[] fa = new int[n];
        int[] fb = new int[n];
        System.arraycopy(a, 0, fa, 0, a.length);
        System.arraycopy(b, 0, fb, 0, b.length);
        ntt(fa, false);
        ntt(fb, false);
        for (int i = 0; i < n; i++) fa[i] = (int) ((long) fa[i] * fb[i] % MOD);
        ntt(fa, true);
        int[] out = new int[need];
        System.arraycopy(fa, 0, out, 0, need);
        return out;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in), 1 << 16);
        String s = null;
        String line;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (!line.isEmpty()) { s = line; break; }
        }
        if (s == null) return;
        int n = s.length();
        int[] a = new int[n];
        int[] revA = new int[n];
        for (int i = 0; i < n; i++) {
            a[i] = s.charAt(i) - '0';
            revA[i] = s.charAt(n - 1 - i) - '0';
        }

        // conv[n - 1 + k] = sum_i a[i] * a[i + k]: pairs of ones at distance k.
        int[] conv = convolution(revA, a);
        StringBuilder sb = new StringBuilder();
        for (int k = 1; k <= n - 1; k++) {
            if (k > 1) sb.append(' ');
            sb.append(conv[n - 1 + k]);
        }
        sb.append('\n');
        System.out.print(sb);
    }
}
