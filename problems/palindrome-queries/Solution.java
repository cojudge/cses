import java.io.*;

/** Reference solution: Palindrome Queries (CSES 2420). Fenwick polynomial hashes. */
public class Main {
    static final long MOD1 = 1000000007L;
    static final long MOD2 = 1000000009L;
    static final long BASE = 9113823L;

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int ops = in.nextInt();
        String str = in.nextToken();
        char[] s = new char[n];
        for (int i = 0; i < n; i++) s[i] = str.charAt(i);

        long[] pow1 = powers(BASE, MOD1, n), invPow1 = invPowers(BASE, MOD1, n);
        long[] pow2 = powers(BASE, MOD2, n), invPow2 = invPowers(BASE, MOD2, n);
        Fenwick f1 = new Fenwick(n, MOD1), r1 = new Fenwick(n, MOD1);
        Fenwick f2 = new Fenwick(n, MOD2), r2 = new Fenwick(n, MOD2);
        for (int i = 0; i < n; i++) {
            int v = s[i] - 'a' + 1;
            addPoint(f1, r1, pow1, invPow1, MOD1, i, v);
            addPoint(f2, r2, pow2, invPow2, MOD2, i, v);
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < ops; i++) {
            int type = in.nextInt();
            if (type == 1) {
                int k = in.nextInt() - 1;
                char x = in.nextToken().charAt(0);
                int delta = (x - 'a' + 1) - (s[k] - 'a' + 1);
                s[k] = x;
                if (delta != 0) {
                    addPoint(f1, r1, pow1, invPow1, MOD1, k, delta);
                    addPoint(f2, r2, pow2, invPow2, MOD2, k, delta);
                }
            } else {
                int a = in.nextInt() - 1, b = in.nextInt() - 1;
                boolean ok = isPalindrome(f1, r1, pow1, invPow1, MOD1, a, b)
                        && isPalindrome(f2, r2, pow2, invPow2, MOD2, a, b);
                sb.append(ok ? "YES\n" : "NO\n");
            }
        }
        System.out.print(sb);
    }

    static void addPoint(Fenwick fwd, Fenwick rev, long[] pow, long[] invPow, long mod, int idx, int delta) {
        long d = ((delta % mod) + mod) % mod;
        fwd.add(idx, d * pow[idx] % mod);
        rev.add(idx, d * invPow[idx] % mod);
    }

    static boolean isPalindrome(Fenwick fwd, Fenwick rev, long[] pow, long[] invPow, long mod, int l, int r) {
        long forward = (fwd.sum(r) - fwd.sum(l - 1) + mod) % mod * invPow[l] % mod;
        long reverse = (rev.sum(r) - rev.sum(l - 1) + mod) % mod * pow[r] % mod;
        return forward == reverse;
    }

    static long[] powers(long base, long mod, int n) {
        long[] p = new long[n + 1];
        p[0] = 1;
        for (int i = 1; i <= n; i++) p[i] = p[i - 1] * base % mod;
        return p;
    }

    static long[] invPowers(long base, long mod, int n) {
        long inv = modPow(base, mod - 2, mod);
        return powers(inv, mod, n);
    }

    static long modPow(long a, long e, long mod) {
        long r = 1;
        while (e > 0) {
            if ((e & 1) == 1) r = r * a % mod;
            a = a * a % mod;
            e >>= 1;
        }
        return r;
    }

    static final class Fenwick {
        private final long[] bit;
        private final int n;
        private final long mod;

        Fenwick(int n, long mod) {
            this.n = n;
            this.mod = mod;
            this.bit = new long[n + 1];
        }

        void add(int idx, long delta) {
            for (int i = idx + 1; i <= n; i += i & -i) {
                bit[i] += delta;
                if (bit[i] >= mod) bit[i] -= mod;
            }
        }

        long sum(int idx) {
            long s = 0;
            for (int i = idx + 1; i > 0; i -= i & -i) {
                s += bit[i];
                if (s >= mod) s -= mod;
            }
            return s;
        }
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        String nextToken() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && c <= ' ');
            if (c == -1) return "";
            StringBuilder sb = new StringBuilder();
            while (c != -1 && c > ' ') {
                sb.append((char) c);
                c = in.read();
            }
            return sb.toString();
        }

        int nextInt() throws IOException {
            return Integer.parseInt(nextToken());
        }
    }
}
