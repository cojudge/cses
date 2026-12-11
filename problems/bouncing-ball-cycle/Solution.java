import java.io.*;

/** Reference solution: Bouncing Ball Cycle (CSES 3216). */
public class Main {
    static long gcd(long a, long b) {
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return a;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder out = new StringBuilder();
        for (int tc = 0; tc < t; tc++) {
            long n = nextLong(in);
            long m = nextLong(in);
            long A = n - 1;
            long B = m - 1;
            long g = gcd(A, B);
            long a = A / g;
            long b = B / g;

            // Unfold the reflections: the ball's folded position at
            // step s is the diagonal point (s, s) reduced modulo the
            // periods 2A and 2B. Both coordinates are back at the
            // start with the initial direction after lcm(2A, 2B)
            // steps.
            long steps = 2 * a * B;

            // Of the unfolded diagonal points s = 0 .. steps-1, the
            // interior cells are each hit four times, edge cells
            // twice and the two visited corners once; counting the
            // distinct folded cells by these classes (with a = A/g,
            // b = B/g coprime) gives the closed form below, where
            // pa, pb are the parities of a and b. It is exact by the
            // hit-multiplicity accounting:
            //   4*interior + 2*edge + 2*corners = steps.
            long pa = a & 1;
            long pb = b & 1;
            long visited = a * b * g - (a - 1) * (b - 1) / 2 - (g - 1)
                    - g * pa * pb + g * pa + g * pb;

            out.append(steps).append(' ').append(visited).append('\n');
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
