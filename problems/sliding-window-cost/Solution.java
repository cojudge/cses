import java.io.*;
import java.util.*;

/** Reference solution: Sliding Window Cost (CSES 1077). Two TreeSets (lower/upper half) with running sums. */
public class Main {
    static TreeSet<Long> low = new TreeSet<>(), high = new TreeSet<>();
    static long sumLow = 0, sumHigh = 0;

    static long val(long key) { return key >> 18; }
    static void toHigh() { long a = low.pollLast(); sumLow -= val(a); high.add(a); sumHigh += val(a); }
    static void toLow() { long a = high.pollFirst(); sumHigh -= val(a); low.add(a); sumLow += val(a); }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        long[] key = new long[n];
        for (int i = 0; i < n; i++) key[i] = ((long) nextInt(in) << 18) | i;
        int want = (k + 1) / 2;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (!low.isEmpty() && key[i] < low.last()) { low.add(key[i]); sumLow += val(key[i]); }
            else { high.add(key[i]); sumHigh += val(key[i]); }
            if (i >= k) {
                long o = key[i - k];
                if (low.remove(o)) sumLow -= val(o); else { high.remove(o); sumHigh -= val(o); }
            }
            if (i >= k - 1) {
                while (low.size() > want) toHigh();
                while (low.size() < want) toLow();
                while (!high.isEmpty() && low.last() > high.first()) { toHigh(); toLow(); }
                long med = val(low.last());
                long cost = med * low.size() - sumLow + sumHigh - med * high.size();
                sb.append(cost).append(i == n - 1 ? '\n' : ' ');
            }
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
