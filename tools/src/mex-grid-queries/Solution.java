import java.io.*;

/** Reference solution: Mex Grid Queries (CSES 1157). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long y = nextLong(in);
        long x = nextLong(in);
        // With zero-based coordinates i = y - 1 and j = x - 1, induction
        // on the bits of i and j shows that cell (i, j) contains i ^ j:
        // this value itself would need i (resp. j) among the earlier
        // indices of its column (resp. row), while every smaller
        // nonnegative integer already occurs to the left or above.
        System.out.println((y - 1) ^ (x - 1));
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
