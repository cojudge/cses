import java.io.*;

/** Reference solution: Multiplication Table (CSES 2422). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long n = nextLong(in);
        long target = (n * n + 1) / 2;

        long lo = 1;
        long hi = n * n;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long count = 0;
            for (long i = 1; i <= n; i++) {
                count += Math.min(n, mid / i);
                if (count >= target) break;
            }
            if (count >= target) hi = mid;
            else lo = mid + 1;
        }
        System.out.println(lo);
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
