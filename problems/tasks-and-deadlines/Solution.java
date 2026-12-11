import java.io.*;
import java.util.*;

/** Reference solution: Tasks and Deadlines (CSES 1630). */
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
        long[] a = new long[n];
        long deadlines = 0;
        for (int i = 0; i < n; i++) { a[i] = nl(); deadlines += nl(); }
        Arrays.sort(a);
        long time = 0, finishSum = 0;
        for (long d : a) { time += d; finishSum += time; }
        System.out.println(deadlines - finishSum);
    }
}
