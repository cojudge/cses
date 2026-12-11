import java.io.*;
import java.math.BigInteger;

/** Reference solution: Next Prime (CSES 3396). Deterministic Miller-Rabin. */
public class Main {
    static final long[] SMALL_PRIMES = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};

    // Deterministic for every m below 318,665,857,834,031,151,167,461
    // when tested against the first 12 prime bases; candidates here
    // stay just above 10^12. BigInteger.modPow handles the products,
    // which overflow 64 bits.
    static boolean isPrime(long m) {
        if (m < 2) return false;
        for (long p : SMALL_PRIMES) {
            if (m % p == 0) return m == p;
        }
        long d = m - 1;
        int s = 0;
        while ((d & 1L) == 0) { d >>= 1; s++; }
        BigInteger mod = BigInteger.valueOf(m);
        BigInteger dBig = BigInteger.valueOf(d);
        BigInteger mMinusOne = mod.subtract(BigInteger.ONE);
        for (long a : SMALL_PRIMES) {
            BigInteger x = BigInteger.valueOf(a).modPow(dBig, mod);
            if (x.equals(BigInteger.ONE) || x.equals(mMinusOne)) continue;
            boolean composite = true;
            for (int r = 1; r < s; r++) {
                x = x.multiply(x).mod(mod);
                if (x.equals(mMinusOne)) { composite = false; break; }
            }
            if (composite) return false;
        }
        return true;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder sb = new StringBuilder();
        for (int tc = 0; tc < t; tc++) {
            long candidate = nextLong(in) + 1;
            if (candidate > 2 && (candidate & 1L) == 0) candidate++;
            while (!isPrime(candidate)) {
                candidate++;
                if (candidate > 2 && (candidate & 1L) == 0) candidate++;
            }
            sb.append(candidate).append('\n');
        }
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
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
