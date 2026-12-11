import java.io.*;
import java.util.*;

/** Reference solution: Sliding Window Mode (CSES 3224). For each frequency, a TreeSet of values with it. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);
        HashMap<Integer, Integer> freq = new HashMap<>();
        @SuppressWarnings("unchecked")
        TreeSet<Integer>[] byFreq = new TreeSet[k + 2];
        for (int f = 0; f <= k + 1; f++) byFreq[f] = new TreeSet<>();
        int maxF = 0;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            int f = freq.getOrDefault(x[i], 0);
            if (f > 0) byFreq[f].remove(x[i]);
            byFreq[f + 1].add(x[i]);
            freq.put(x[i], f + 1);
            if (f + 1 > maxF) maxF = f + 1;
            if (i >= k) {
                int o = x[i - k], g = freq.get(o);
                byFreq[g].remove(o);
                if (g > 1) byFreq[g - 1].add(o);
                freq.put(o, g - 1);
                if (byFreq[maxF].isEmpty()) maxF--;
            }
            if (i >= k - 1) sb.append(byFreq[maxF].first()).append(i == n - 1 ? '\n' : ' ');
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
