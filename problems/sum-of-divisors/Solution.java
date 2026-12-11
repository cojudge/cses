import java.io.*;

/** Reference solution: Sum of Divisors (CSES 1082). */
public class Main {
    static final long MOD = 1000000007L;

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long n = nextLong(in);
        long ans = 0;
        long left = 1;
        while (left <= n) {
            long q = n / left;
            long right = n / q;
            // Sum of d = left..right, taken modulo MOD. Divide the even
            // factor by two first so no intermediate exceeds 64 bits.
            long cnt = right - left + 1;
            long blockSum;
            if ((cnt & 1L) == 0) {
                blockSum = (cnt / 2 % MOD) * ((left + right) % MOD) % MOD;
            } else {
                blockSum = (cnt % MOD) * (((left + right) / 2) % MOD) % MOD;
            }
            ans = (ans + blockSum * (q % MOD)) % MOD;
            left = right + 1;
        }
        System.out.println(ans);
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
