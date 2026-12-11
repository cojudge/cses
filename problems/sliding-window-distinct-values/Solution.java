import java.io.*;
import java.util.*;

/** Reference solution: Sliding Window Distinct Values (CSES 3222). Coordinate compression + counts. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);
        int[] sorted = x.clone();
        Arrays.sort(sorted);
        int[] id = new int[n];
        for (int i = 0; i < n; i++) id[i] = Arrays.binarySearch(sorted, x[i]);
        int[] cnt = new int[n];
        int distinct = 0;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (cnt[id[i]]++ == 0) distinct++;
            if (i >= k && --cnt[id[i - k]] == 0) distinct--;
            if (i >= k - 1) sb.append(distinct).append(i == n - 1 ? '\n' : ' ');
        }
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
