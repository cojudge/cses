import java.io.*;
import java.util.Arrays;
import java.util.PriorityQueue;

/** Reference solution: K Subset Sums II (CSES 3109). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        int k = nextInt(in);
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = nextLong(in);
        Arrays.sort(a);

        // Subsets of size m are position tuples p0 < p1 < ... < p(m-1).
        // Start from (0, 1, ..., m-1). From a state we may increment
        // any position p by one (if it stays below the next position's
        // current index, capped by the limit passed along). To visit
        // each subset once, successors increment the LAST changed
        // position again, or switch to incrementing the position just
        // left of it (the classic k-smallest-incremental-tuples
        // generation). Heap entries: (sum, posChanged, curIndex, limit).
        long sum0 = 0;
        for (int i = 0; i < m; i++) sum0 += a[i];

        StringBuilder out = new StringBuilder();
        out.append(sum0);
        int produced = 1;
        // Entry: {sum, posChanged, curIndex, limit}
        PriorityQueue<long[]> pq = new PriorityQueue<>((p, q) -> Long.compare(p[0], q[0]));
        if (m < n) pq.add(new long[] {sum0 - a[m - 1] + a[m], m - 1, m, n});
        while (produced < k && !pq.isEmpty()) {
            long[] cur = pq.poll();
            long s = cur[0];
            int p = (int) cur[1];
            int idx = (int) cur[2];
            int limit = (int) cur[3];
            out.append(' ').append(s);
            produced++;
            if (idx + 1 < limit) {
                pq.add(new long[] {s - a[idx] + a[idx + 1], p, idx + 1, limit});
            }
            if (p > 0) {
                pq.add(new long[] {s - a[p - 1] + a[p], p - 1, p, idx});
            }
        }
        System.out.println(out);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        boolean neg = false;
        while (b < '0' || b > '9') {
            if (b == '-') neg = true;
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
