import java.io.*;
import java.util.*;

/** Reference solution: Subarray Sums II (CSES 1661). */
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
        long[] prefix = new long[n + 1];
        for (int i = 1; i <= n; i++) prefix[i] = prefix[i - 1] + nl();
        // sort prefix sums once, then count pairs (j < i) with prefix[i] - prefix[j] = x via a hash-free scan
        HashMap<Long, Integer> cnt = new HashMap<>();
        long total = 0;
        cnt.put(0L, 1);
        for (int i = 1; i <= n; i++) {
            total += cnt.getOrDefault(prefix[i] - x, 0);
            cnt.merge(prefix[i], 1, Integer::sum);
        }
        System.out.println(total);
    }
}
