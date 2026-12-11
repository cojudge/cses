import java.io.*;
import java.util.*;

/** Reference solution: Sliding Window Median (CSES 1076). Two TreeSets of value*2^18+index keys. */
public class Main {
    static TreeSet<Long> low = new TreeSet<>(), high = new TreeSet<>();

    static void balance(int k) {
        int want = (k + 1) / 2; // low holds the smaller ceil(k/2) elements of a full window
        while (low.size() > want) high.add(low.pollLast());
        while (low.size() < want && !high.isEmpty()) low.add(high.pollFirst());
        while (!high.isEmpty() && low.last() > high.first()) { long a = low.pollLast(), b = high.pollFirst(); low.add(b); high.add(a); }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), k = nextInt(in);
        long[] key = new long[n];
        for (int i = 0; i < n; i++) key[i] = ((long) nextInt(in) << 18) | i;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (!low.isEmpty() && key[i] < low.last()) low.add(key[i]); else high.add(key[i]);
            if (i >= k) { if (!low.remove(key[i - k])) high.remove(key[i - k]); }
            if (i >= k - 1) { balance(k); sb.append(low.last() >> 18).append(i == n - 1 ? '\n' : ' '); }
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
