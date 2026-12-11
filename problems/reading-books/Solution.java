import java.io.*;
import java.util.*;

/** Reference solution: Reading Books (CSES 1631). */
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
        long sum = 0, max = 0;
        for (int i = 0; i < n; i++) { long t = nl(); sum += t; max = Math.max(max, t); }
        System.out.println(Math.max(sum, 2 * max));
    }
}
