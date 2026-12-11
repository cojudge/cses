import java.io.*;

/** Reference solution: Water Containers Queries (CSES 3214). */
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
        int n = nextInt(in);
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            long a = nextLong(in);
            long b = nextLong(in);
            long x = nextLong(in);
            // Pouring only ever creates multiples of gcd(a, b), and
            // by Bézout's identity every such multiple up to a can be
            // produced in container A.
            boolean possible = x <= a && x % gcd(a, b) == 0;
            out.append(possible ? "YES" : "NO").append('\n');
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
