import java.io.*;
import java.util.*;

/** Reference solution: Distinct Values Subsequences (CSES 3421). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }

    public static void main(String[] args) throws IOException {
        final long MOD = 1_000_000_007L;
        int n = ni();
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = ni();
        Arrays.sort(x);
        long ways = 1;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j < n && x[j] == x[i]) j++;
            ways = ways * (j - i + 1) % MOD;     // skip the value, or take one of its copies
            i = j;
        }
        System.out.println(((ways - 1) % MOD + MOD) % MOD);
    }
}
