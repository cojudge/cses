import java.io.*;
import java.util.*;

/** Reference solution: Missing Coin Sum (CSES 2183). */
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
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = ni();
        Arrays.sort(x);
        long reach = 0;          // all sums in [1, reach] are possible
        for (int c : x) {
            if (c > reach + 1) break;
            reach += c;
        }
        System.out.println(reach + 1);
    }
}
