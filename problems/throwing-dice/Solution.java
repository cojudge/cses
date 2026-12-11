import java.io.*;

/** Reference solution: Throwing Dice (CSES 1096). Matrix exponentiation. */
public class Main {
    static final long MOD = 1000000007L;
    static final int SIZE = 6;

    static long[][] multiply(long[][] left, long[][] right) {
        long[][] out = new long[SIZE][SIZE];
        for (int i = 0; i < SIZE; i++) {
            for (int k = 0; k < SIZE; k++) {
                if (left[i][k] == 0) continue;
                long lik = left[i][k];
                for (int j = 0; j < SIZE; j++) {
                    out[i][j] = (out[i][j] + lik * right[k][j]) % MOD;
                }
            }
        }
        return out;
    }

    static long[][] power(long[][] mat, long exp) {
        long[][] result = new long[SIZE][SIZE];
        for (int i = 0; i < SIZE; i++) result[i][i] = 1;
        while (exp > 0) {
            if ((exp & 1L) != 0) result = multiply(result, mat);
            mat = multiply(mat, mat);
            exp >>= 1;
        }
        return result;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long n = nextLong(in);

        // State S[s] = [f(s), f(s-1), ..., f(s-5)]^T. S[s+1] = T * S[s]
        // where the first row of T is all ones and the rest shifts down.
        long[][] transition = new long[SIZE][SIZE];
        for (int j = 0; j < SIZE; j++) transition[0][j] = 1;
        for (int i = 1; i < SIZE; i++) transition[i][i - 1] = 1;

        long[][] powered = power(transition, n);
        // S[0] = [1, 0, 0, 0, 0, 0]^T (f(0) = 1, f(negative) = 0),
        // so f[n] is the (0,0) entry of T^n.
        System.out.println(powered[0][0]);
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
