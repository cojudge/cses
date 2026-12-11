import java.io.*;
import java.util.*;

/** Reference solution: Sliding Window Mex (CSES 3219). Counts of 0..k and a TreeSet of missing values. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);
        int[] cnt = new int[k + 1];
        TreeSet<Integer> missing = new TreeSet<>();
        for (int v = 0; v <= k; v++) missing.add(v);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (x[i] <= k && cnt[x[i]]++ == 0) missing.remove(x[i]);
            if (i >= k) { int o = x[i - k]; if (o <= k && --cnt[o] == 0) missing.add(o); }
            if (i >= k - 1) sb.append(missing.first()).append(i == n - 1 ? '\n' : ' ');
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
