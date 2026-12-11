import java.io.*;
import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

/** Reference solution: Bubble Sort Rounds I (CSES 3151). */
public class Main {
    static final class Fenwick {
        final int[] bit;
        Fenwick(int n) {
            bit = new int[n + 1];
        }
        void add(int idx, int delta) {
            for (int i = idx + 1; i < bit.length; i += i & -i) bit[i] += delta;
        }
        int sumUpTo(int idx) { // inclusive, 0-based
            int s = 0;
            for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
            return s;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);

        int[] sorted = x.clone();
        Arrays.sort(sorted);
        Map<Integer, Integer> rank = new HashMap<>();
        for (int i = 0; i < n; i++) {
            if (!rank.containsKey(sorted[i])) rank.put(sorted[i], rank.size());
        }

        // In one round an element moves left at most once, and it must
        // cross every greater element initially before it. The number
        // of rounds is the maximum, over all elements, of that count
        // of greater predecessors.
        Fenwick bit = new Fenwick(rank.size());
        int answer = 0;
        for (int i = 0; i < n; i++) {
            int r = rank.get(x[i]);
            int notGreaterBefore = bit.sumUpTo(r);
            int greaterBefore = i - notGreaterBefore;
            if (greaterBefore > answer) answer = greaterBefore;
            bit.add(r, 1);
        }
        System.out.println(answer);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
