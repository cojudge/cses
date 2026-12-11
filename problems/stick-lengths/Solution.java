import java.io.*;
import java.util.*;

/** Reference solution: Stick Lengths (CSES 1074). */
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
        int[] p = new int[n];
        for (int i = 0; i < n; i++) p[i] = ni();
        Arrays.sort(p);
        long median = p[n / 2], cost = 0;
        for (int v : p) cost += Math.abs(v - median);
        System.out.println(cost);
    }
}
