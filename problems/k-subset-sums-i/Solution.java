import java.io.*;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.PriorityQueue;

/** Reference solution: K Subset Sums I (CSES 3108). */
public class Main {
    // k smallest subset sums (including 0) of a nonnegative sorted
    // array, generated in order. State = (sum, last taken index);
    // successors add the next element or swap the last taken one for
    // the next. Each subset (as an increasing index sequence) is
    // generated exactly once.
    static long[] smallestSubsetSums(long[] a, int k) {
        int n = a.length;
        long[] res = new long[k];
        res[0] = 0;
        int produced = 1;
        if (n == 0) return new long[] {0};
        PriorityQueue<long[]> pq = new PriorityQueue<>((p, q) -> Long.compare(p[0], q[0]));
        pq.add(new long[] {a[0], 0});
        while (produced < k && !pq.isEmpty()) {
            long[] cur = pq.poll();
            long s = cur[0];
            int idx = (int) cur[1];
            res[produced++] = s;
            if (idx + 1 < n) {
                pq.add(new long[] {s + a[idx + 1], idx + 1});
                pq.add(new long[] {s - a[idx] + a[idx + 1], idx + 1});
            }
        }
        return Arrays.copyOf(res, produced);
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int k = nextInt(in);
        long[] x = new long[n];
        long negTotal = 0;
        List<Long> positives = new ArrayList<>();
        List<Long> negAbsList = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            long v = nextLong(in);
            x[i] = v;
            if (v < 0) {
                negTotal += v;
                negAbsList.add(-v);
            } else {
                positives.add(v);
            }
        }
        long[] posArr = positives.stream().mapToLong(Long::longValue).toArray();
        long[] negAbs = negAbsList.stream().mapToLong(Long::longValue).toArray();
        Arrays.sort(posArr);
        Arrays.sort(negAbs);

        // A subset sum = (sum of chosen positives) + (sum of chosen
        // negatives). Choosing a set of negatives with absolute sum t
        // contributes negTotal + (totalAbsOfNegatives - t) relative to
        // taking all negatives; as t ranges over subset sums of
        // negAbs, the contributions in increasing order are
        // negTotal + (subset sums of negAbs in increasing order) via
        // the complement bijection. Generate both sides' smallest
        // subset sums, shift the negative side, and combine the two
        // sorted streams into the k smallest pair sums with a heap.
        long[] posSums = smallestSubsetSums(posArr, k);
        long[] negSums = smallestSubsetSums(negAbs, k);
        for (int i = 0; i < negSums.length; i++) negSums[i] += negTotal;

        StringBuilder out = new StringBuilder();
        // Heap entries: {sum, i, j}; successors (i+1, j) always, and
        // (i, j+1) only from i == 0 to generate each pair once.
        PriorityQueue<long[]> pq = new PriorityQueue<>((p, q) -> Long.compare(p[0], q[0]));
        pq.add(new long[] {posSums[0] + negSums[0], 0, 0});
        for (int produced = 0; produced < k; produced++) {
            long[] cur = pq.poll();
            int i = (int) cur[1];
            int j = (int) cur[2];
            out.append(cur[0]);
            if (produced + 1 < k) out.append(' ');
            if (i + 1 < posSums.length) {
                pq.add(new long[] {posSums[i + 1] + negSums[j], i + 1, j});
            }
            if (i == 0 && j + 1 < negSums.length) {
                pq.add(new long[] {posSums[i] + negSums[j + 1], i, j + 1});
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
