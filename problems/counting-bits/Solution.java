import java.io.*;

/** Reference solution: Counting Bits (CSES 1146). Recursive split on the highest bit, done iteratively. */
public class Main {
    public static void main(String[] args) throws IOException {
        long n = nextLong();
        long total = 0, onesAbove = 0;
        // Walk bits from high to low; when bit b of n is set, the numbers
        // [prefix, prefix + 2^b) contribute b*2^(b-1) low ones plus onesAbove*2^b.
        for (int b = 50; b >= 0; b--) {
            if (((n >> b) & 1) == 0) continue;
            long block = 1L << b;
            total += onesAbove * block + (b == 0 ? 0 : (long) b * (block >> 1));
            onesAbove++;
        }
        total += onesAbove; // the number n itself
        System.out.println(total);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
