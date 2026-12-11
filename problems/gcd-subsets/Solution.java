import java.io.*;

/** Reference solution: GCD Subsets (CSES 3161). */
public class Main {
    static final int MOD = 1_000_000_007;

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] freq = new int[n + 1];
        for (int i = 0; i < n; i++) {
            int x = nextInt(in);
            if (x <= n) freq[x]++;
        }

        int[] pow2 = new int[n + 1];
        pow2[0] = 1;
        for (int i = 1; i <= n; i++) pow2[i] = (pow2[i - 1] * 2) % MOD;

        // total[d] = number of elements divisible by d.
        int[] total = new int[n + 1];
        for (int d = 1; d <= n; d++) {
            int sum = 0;
            for (int multiple = d; multiple <= n; multiple += d) sum += freq[multiple];
            total[d] = sum;
        }

        // exact[d] counts subsets with gcd exactly d. Starting from
        // F(d) = 2^total[d] - 1 (subsets whose gcd is a multiple of d)
        // and subtracting the exact counts of proper multiples, from
        // large d downwards, is Möbius inversion over the divisor lattice.
        int[] exact = new int[n + 1];
        for (int d = n; d >= 1; d--) {
            long value = pow2[total[d]] - 1L;
            for (int multiple = 2 * d; multiple <= n; multiple += d) {
                value -= exact[multiple];
                if (value < 0) value += MOD;
            }
            exact[d] = (int) (value % MOD);
            if (exact[d] < 0) exact[d] += MOD;
        }

        StringBuilder out = new StringBuilder();
        for (int d = 1; d <= n; d++) {
            if (d > 1) out.append(' ');
            out.append(exact[d]);
        }
        System.out.println(out);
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
