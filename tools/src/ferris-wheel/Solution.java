import java.io.*;
import java.util.*;

/** Reference solution: Ferris Wheel (CSES 1090). */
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
        int[] w = new int[n];
        for (int i = 0; i < n; i++) w[i] = ni();
        Arrays.sort(w);
        int lo = 0, hi = n - 1, gondolas = 0;
        while (lo <= hi) {
            if (lo < hi && (long) w[lo] + w[hi] <= x) lo++;
            hi--;
            gondolas++;
        }
        System.out.println(gondolas);
    }
}
