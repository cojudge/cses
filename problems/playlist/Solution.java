import java.io.*;
import java.util.*;

/** Reference solution: Playlist (CSES 1141). */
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
        int[] k = new int[n];
        for (int i = 0; i < n; i++) k[i] = ni();
        int[] sorted = k.clone();
        Arrays.sort(sorted);
        int m = 0;                            // keep only distinct values
        for (int i = 0; i < n; i++) if (i == 0 || sorted[i] != sorted[i - 1]) sorted[m++] = sorted[i];
        int[] last = new int[m];              // last index + 1 of each compressed id
        int left = 0, best = 0;
        for (int i = 0; i < n; i++) {
            int id = Arrays.binarySearch(sorted, 0, m, k[i]);
            left = Math.max(left, last[id]);
            last[id] = i + 1;
            best = Math.max(best, i + 1 - left);
        }
        System.out.println(best);
    }
}
