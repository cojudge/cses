import java.io.*;
import java.util.*;

/** Reference solution: Nested Ranges Check (CSES 2168). */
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
        int[] x = new int[n], y = new int[n];
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) { x[i] = ni(); y[i] = ni(); idx[i] = i; }
        // start ascending; for equal starts, end descending
        Arrays.sort(idx, (p, q) -> x[p] != x[q] ? Integer.compare(x[p], x[q]) : Integer.compare(y[q], y[p]));
        boolean[] contains = new boolean[n], contained = new boolean[n];
        int maxEnd = 0;
        for (int t = 0; t < n; t++) {
            int i = idx[t];
            if (maxEnd >= y[i]) contained[i] = true;
            maxEnd = Math.max(maxEnd, y[i]);
        }
        int minEnd = Integer.MAX_VALUE;
        for (int t = n - 1; t >= 0; t--) {
            int i = idx[t];
            if (minEnd <= y[i]) contains[i] = true;
            minEnd = Math.min(minEnd, y[i]);
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) sb.append(contains[i] ? '1' : '0').append(i + 1 < n ? ' ' : '\n');
        for (int i = 0; i < n; i++) sb.append(contained[i] ? '1' : '0').append(i + 1 < n ? ' ' : '\n');
        System.out.print(sb);
    }
}
