import java.io.*;
import java.util.ArrayList;

/** Reference solution: Sorting Methods (CSES 1162). */
public class Main {
    static final class Fenwick {
        final int[] bit;
        Fenwick(int n) {
            bit = new int[n + 1];
        }
        void add(int idx, int delta) {
            for (int i = idx; i < bit.length; i += i & -i) bit[i] += delta;
        }
        int sumUpTo(int idx) {
            int s = 0;
            for (int i = idx; i > 0; i -= i & -i) s += bit[i];
            return s;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] p = new int[n + 1];
        for (int i = 1; i <= n; i++) p[i] = nextInt(in);

        // Method 1: inversion count (adjacent swaps).
        Fenwick bit = new Fenwick(n);
        long inversions = 0;
        for (int i = 1; i <= n; i++) {
            int notGreaterBefore = bit.sumUpTo(p[i]);
            inversions += (i - 1) - notGreaterBefore;
            bit.add(p[i], 1);
        }

        // Method 2: minimum swaps of any two elements = n - cycles
        // in the permutation i -> p[i].
        boolean[] visited = new boolean[n + 1];
        int cycles = 0;
        for (int i = 1; i <= n; i++) {
            if (visited[i]) continue;
            cycles++;
            int cur = i;
            while (!visited[cur]) {
                visited[cur] = true;
                cur = p[cur];
            }
        }
        long swapAny = n - cycles;

        // Method 3: move any element anywhere = n - (longest
        // increasing subsequence length).
        ArrayList<Integer> tails = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            int v = p[i];
            int lo = 0, hi = tails.size();
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (tails.get(mid) < v) lo = mid + 1;
                else hi = mid;
            }
            if (lo == tails.size()) tails.add(v);
            else tails.set(lo, v);
        }
        long moveAnywhere = n - tails.size();

        // Method 4: move elements to the front. Unmoved elements form
        // a suffix of the sorted array (the largest values) appearing
        // in order; scan values downward while positions decrease.
        int[] posOfValue = new int[n + 1];
        for (int i = 1; i <= n; i++) posOfValue[p[i]] = i;
        int kept = 0;
        int prevPos = Integer.MAX_VALUE;
        for (int v = n; v >= 1; v--) {
            if (posOfValue[v] < prevPos) {
                kept++;
                prevPos = posOfValue[v];
            } else {
                break;
            }
        }
        long moveToFront = n - kept;

        System.out.println(inversions + " " + swapAny + " " + moveAnywhere + " " + moveToFront);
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
