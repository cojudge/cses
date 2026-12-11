import java.io.*;

/** Reference solution: Bouncing Ball Steps (CSES 3215). */
public class Main {
    // Position (1-based) of a ball bouncing between 1 and size,
    // starting at 1 moving forward, after s steps.
    static long bouncePos(long size, long s) {
        long period = 2 * (size - 1);
        long r = s % period;
        if (r < size) return r + 1;
        return 2 * size - 1 - r;
    }

    // Number of times the ball was at a border (position 1 or size)
    // at some step in 1..s (a border arrival that reverses it).
    static long borderHits(long size, long s) {
        if (s <= 0) return 0;
        long period = 2 * (size - 1);
        long full = s / period;
        long rem = s % period;
        long count = full * 2;
        // Positions in the partial period: step p (1<=p<=rem) is at a
        // border iff p == size - 1 (position size) or p == period
        // (position 1, only when rem == period, impossible here since
        // rem < period; p == period never occurs).
        if (rem >= size - 1) count += 1; // hit the far border
        return count;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder out = new StringBuilder();
        for (int tc = 0; tc < t; tc++) {
            long n = nextLong(in);
            long m = nextLong(in);
            long k = nextLong(in);
            long row = bouncePos(n, k);
            long col = bouncePos(m, k);
            // Direction changes: steps where row or column is at a
            // border. A corner step (both borders) counts once, hence
            // subtract the corner steps, counted by CRT over the four
            // border-phase combinations modulo lcm(periodN, periodM).
            long changes = borderHits(n, k) + borderHits(m, k) - cornerSteps(n, m, k);
            out.append(row).append(' ').append(col).append(' ').append(changes).append('\n');
        }
        System.out.print(out);
    }

    static long gcd(long a, long b) {
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return a;
    }

    static long lcm(long a, long b) {
        // a, b <= 2e9, so the lcm can overflow 64 bits in principle
        // (up to ~4e18, fits in signed 64 since (2e9)^2 = 4e18 < 9.2e18).
        return a / gcd(a, b) * b;
    }

    // Extended gcd: returns {g, x, y} with a*x + b*y = g.
    static long[] egcd(long a, long b) {
        if (b == 0) return new long[] {a, 1, 0};
        long[] r = egcd(b, a % b);
        return new long[] {r[0], r[2], r[1] - (a / b) * r[2]};
    }

    // Steps s in [1, k] at a corner: row phase in {0, n-1} modulo
    // periodN and column phase in {0, m-1} modulo periodM.
    static long cornerSteps(long n, long m, long k) {
        if (k <= 0) return 0;
        long pN = 2 * (n - 1);
        long pM = 2 * (m - 1);
        long g = gcd(pN, pM);
        long L = pN / g * pM;
        long total = 0;
        long[] borderN = {0, n - 1};
        long[] borderM = {0, m - 1};
        for (long a : borderN) {
            for (long b : borderM) {
                if ((b - a) % g != 0) continue;
                long pNred = pN / g;
                long pMred = pM / g;
                long inv = egcd(pNred, pMred)[1] % pMred;
                if (inv < 0) inv += pMred;
                long t = ((b - a) / g * inv) % pMred;
                if (t < 0) t += pMred;
                long s0 = a + pN * t;
                if (s0 == 0) total += k / L;
                else if (s0 <= k) total += 1 + (k - s0) / L;
            }
        }
        return total;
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
