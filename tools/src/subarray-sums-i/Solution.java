import java.io.*;
import java.util.*;

/** Reference solution: Subarray Sums I (CSES 1660). */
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
        int n = ni();
        long x = nl();
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = nl();
        long sum = 0, count = 0;
        int left = 0;
        for (int right = 0; right < n; right++) {
            sum += a[right];
            while (sum > x) sum -= a[left++];
            if (sum == x) count++;
        }
        System.out.println(count);
    }
}
