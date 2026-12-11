import java.io.*;
import java.util.*;

/** Reference solution: Increasing Subsequence II (CSES 1748). */
public class Main {
    static final int MOD = 1000000007;

    static void bitAdd(int[] bit, int idx, int delta) {
        for (; idx < bit.length; idx += idx & -idx) {
            bit[idx] += delta;
            if (bit[idx] >= MOD) bit[idx] -= MOD;
        }
    }

    static int bitSum(int[] bit, int idx) {
        long s = 0;
        for (; idx > 0; idx -= idx & -idx) {
            s += bit[idx];
            if (s >= MOD) s -= MOD;
        }
        return (int) s;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);

        int[] values = x.clone();
        Arrays.sort(values);
        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || values[i] != values[i - 1]) values[m++] = values[i];
        }

        int[] bit = new int[m + 2];
        long total = 0;
        for (int v : x) {
            int c = Arrays.binarySearch(values, 0, m, v) + 1; // 1-based
            int cur = bitSum(bit, c - 1) + 1; // strictly smaller values only
            if (cur >= MOD) cur -= MOD;
            bitAdd(bit, c, cur);
            total += cur;
            if (total >= MOD) total -= MOD;
        }
        System.out.println(total % MOD);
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
