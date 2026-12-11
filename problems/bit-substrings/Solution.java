import java.io.*;
import java.util.ArrayList;
import java.util.List;

/** Reference solution: Bit Substrings (CSES 2115). */
public class Main {
    static final int MOD1 = 998244353;
    static final int MOD2 = 1004535809;
    static final int PRIMITIVE = 3;

    static int modPow(long a, long e, int mod) {
        long r = 1;
        a %= mod;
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
            int wlen = modPow(PRIMITIVE, (mod - 1) / len, mod);
            if (invert) wlen = modPow(wlen, mod - 2, mod);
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
            int nInv = modPow(n, mod - 2, mod);
            for (int i = 0; i < n; i++) a[i] = (int) ((long) a[i] * nInv % mod);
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
        int[] res = new int[need];
        System.arraycopy(fa, 0, res, 0, need);
        return res;
    }

    // Exact convolution for the coefficient sizes that occur here
    // (at most (n+1)^2 < MOD1 * MOD2), via two NTT primes and CRT.
    static long[] convolution(int[] a, int[] b) {
        int[] r1 = convolutionMod(a, b, MOD1);
        int[] r2 = convolutionMod(a, b, MOD2);
        long inv = modPow(MOD1, MOD2 - 2, MOD2);
        long[] res = new long[r1.length];
        for (int i = 0; i < r1.length; i++) {
            long t = (r2[i] - r1[i]) % MOD2;
            if (t < 0) t += MOD2;
            t = t * inv % MOD2;
            res[i] = r1[i] + (long) MOD1 * t;
        }
        return res;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        String s = nextToken(in);
        int n = s.length();

        // h[t] = (length of the t-th zero gap) + 1: the gap before
        // the first one, between consecutive ones, and after the
        // last one. A substring whose first and last ones are ones
        // i..i+k-1 can start in h[i-1] places and end in h[i+k-1]
        // places, so for k >= 1 the answer is the autocorrelation
        // sum_t h[t] * h[t+k] of the gap sequence.
        List<Integer> ones = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '1') ones.add(i);
        }
        int m = ones.size();

        List<Integer> hList = new ArrayList<>();
        int prev = -1;
        for (int pos : ones) {
            hList.add(pos - prev);
            prev = pos;
        }
        hList.add(n - prev);
        int L = hList.size();
        int[] h = new int[L];
        long zerosOnly = 0;
        for (int i = 0; i < L; i++) {
            h[i] = hList.get(i);
            long gap = h[i] - 1L;
            zerosOnly += gap * (gap + 1) / 2;
        }

        long[] answer = new long[n + 1];
        answer[0] = zerosOnly;

        if (m > 0) {
            int[] rev = new int[L];
            for (int i = 0; i < L; i++) rev[i] = h[L - 1 - i];
            long[] conv = convolution(h, rev);
            // conv[L-1+k] = sum_t h[t] * h[t+k].
            for (int k = 1; k <= m; k++) {
                answer[k] = conv[L - 1 + k];
            }
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i <= n; i++) {
            if (i > 0) out.append(' ');
            out.append(answer[i]);
        }
        System.out.println(out);
    }

    static String nextToken(DataInputStream in) throws IOException {
        int b = in.read();
        while (b != -1 && b <= ' ') b = in.read();
        StringBuilder sb = new StringBuilder();
        while (b != -1 && b > ' ') {
            sb.append((char) b);
            b = in.read();
        }
        return sb.toString();
    }
}
