import java.io.*;
import java.util.ArrayList;
import java.util.BitSet;
import java.util.List;

/** Reference solution: Square Subsets (CSES 3193). */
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
        int[] xs = new int[n];
        int maxX = 0;
        for (int i = 0; i < n; i++) {
            xs[i] = nextInt(in);
            if (xs[i] > maxX) maxX = xs[i];
        }

        // Smallest prime factor sieve up to maxX, and prime indices.
        int limit = Math.max(2, maxX);
        int[] spf = new int[limit + 1];
        for (int i = 2; i <= limit; i++) {
            if (spf[i] == 0) {
                spf[i] = i;
                if ((long) i * i <= limit) {
                    for (long j = (long) i * i; j <= limit; j += i) {
                        if (spf[(int) j] == 0) spf[(int) j] = i;
                    }
                }
            }
        }
        spf[1] = 1;
        int[] primeIndex = new int[limit + 1];
        List<Integer> primes = new ArrayList<>();
        for (int v = 2; v <= limit; v++) {
            if (spf[v] == v) {
                primeIndex[v] = primes.size();
                primes.add(v);
            }
        }

        // Parity vector of each number over GF(2) (primes with odd
        // exponent). A subset product is a square iff the xor of the
        // vectors is zero; the number of such subsets is
        // 2^(n - rank) for the linear system over GF(2).
        BitSet[] basis = new BitSet[primes.size()];
        int rank = 0;
        for (int x : xs) {
            BitSet v = new BitSet(primes.size());
            int t = x;
            while (t > 1) {
                int p = spf[t];
                int odd = 0;
                while (t % p == 0) {
                    t /= p;
                    odd ^= 1;
                }
                if (odd == 1) v.set(primeIndex[p]);
            }
            while (!v.isEmpty()) {
                int b = v.length() - 1;
                if (basis[b] == null) {
                    basis[b] = (BitSet) v.clone();
                    rank++;
                    break;
                }
                v.xor(basis[b]);
            }
        }
        System.out.println(powMod(2, n - rank));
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
