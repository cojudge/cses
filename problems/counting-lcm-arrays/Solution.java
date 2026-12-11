import java.io.*;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Reference solution: Counting LCM Arrays (CSES 3169). */
public class Main {
    static final long MOD = 1_000_000_007L;

    static long[][] mul(long[][] a, long[][] b) {
        return new long[][] {
            {
                (a[0][0] * b[0][0] + a[0][1] * b[1][0]) % MOD,
                (a[0][0] * b[0][1] + a[0][1] * b[1][1]) % MOD
            },
            {
                (a[1][0] * b[0][0] + a[1][1] * b[1][0]) % MOD,
                (a[1][0] * b[0][1] + a[1][1] * b[1][1]) % MOD
            }
        };
    }

    // f(e, n): exponent sequences of length n over 0..e with no two
    // consecutive exponents below e. Track sequences ending with e
    // (A) versus ending below e (B): A' = A + B, B' = e * A, starting
    // from (A, B) = (1, e) at length 1. The transition matrix is
    // [[1, 1], [e, 0]], raised to the power n - 1.
    static long countForExponent(long e, long n, Map<Long, Long> cache) {
        if (n == 1) return (e + 1) % MOD;
        long key = (e << 32) | n;
        Long cached = cache.get(key);
        if (cached != null) return cached;

        long[][] base = {{1, 1}, {e % MOD, 0}};
        long[][] res = {{1, 0}, {0, 1}};
        long power = n - 1;
        while (power > 0) {
            if ((power & 1L) == 1L) res = mul(base, res);
            base = mul(base, base);
            power >>= 1;
        }
        long endingMax = (res[0][0] + res[0][1] * (e % MOD)) % MOD;
        long endingLow = (res[1][0] + res[1][1] * (e % MOD)) % MOD;
        long total = (endingMax + endingLow) % MOD;
        cache.put(key, total);
        return total;
    }

    static List<Integer> exponentsOf(int k) {
        List<Integer> exps = new ArrayList<>();
        int rem = k;
        for (int p = 2; (long) p * p <= rem; p += (p == 2 ? 1 : 2)) {
            if (rem % p == 0) {
                int cnt = 0;
                while (rem % p == 0) {
                    rem /= p;
                    cnt++;
                }
                exps.add(cnt);
            }
        }
        if (rem > 1) exps.add(1);
        return exps;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        Map<Long, Long> cache = new HashMap<>();
        StringBuilder out = new StringBuilder();
        for (int caseIdx = 0; caseIdx < t; caseIdx++) {
            long n = nextLong(in);
            int k = nextInt(in);
            // Each a[i] divides k, and the prime-power choices are
            // independent (Chinese remainder), so the total count is
            // the product of the per-prime counts.
            long answer = 1;
            for (int e : exponentsOf(k)) {
                answer = answer * countForExponent(e, n, cache) % MOD;
            }
            out.append(answer).append('\n');
        }
        System.out.print(out);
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

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
