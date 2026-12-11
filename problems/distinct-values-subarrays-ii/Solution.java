import java.io.*;
import java.util.*;

/** Reference solution: Distinct Values Subarrays II (CSES 2428). */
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
        int n = ni(), k = ni();
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = ni();
        int[] sorted = x.clone();
        Arrays.sort(sorted);
        int m = 0;
        for (int i = 0; i < n; i++) if (i == 0 || sorted[i] != sorted[i - 1]) sorted[m++] = sorted[i];
        int[] id = new int[n];
        for (int i = 0; i < n; i++) id[i] = Arrays.binarySearch(sorted, 0, m, x[i]);
        int[] cnt = new int[m];
        int distinct = 0, left = 0;
        long total = 0;
        for (int right = 0; right < n; right++) {
            if (cnt[id[right]]++ == 0) distinct++;
            while (distinct > k) {
                if (--cnt[id[left]] == 0) distinct--;
                left++;
            }
            total += right - left + 1;
        }
        System.out.println(total);
    }
}
