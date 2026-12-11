import java.io.*;
import java.util.Arrays;
import java.util.TreeSet;

/** Reference solution: Bubble Sort Rounds II (CSES 3152). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        long k = nextLong(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);

        // Order elements by increasing value, ties by initial position.
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        final int[] values = x;
        Arrays.sort(order, (a, b) -> {
            if (values[a] != values[b]) return Integer.compare(values[a], values[b]);
            return Integer.compare(a, b);
        });

        // After k rounds an element can have moved left at most k
        // positions. Processing elements in increasing value order
        // and giving each the earliest still-free position at least
        // initialPos - k yields exactly the array bubble sort
        // reaches after k rounds.
        TreeSet<Integer> available = new TreeSet<>();
        for (int i = 0; i < n; i++) available.add(i);
        int[] result = new int[n];
        for (int idx : order) {
            long lo = Math.max(0L, (long) idx - k);
            Integer pos = available.ceiling((int) lo);
            if (pos == null) throw new IllegalStateException("no position available");
            available.remove(pos);
            result[pos] = x[idx];
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(' ');
            out.append(result[i]);
        }
        System.out.println(out);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
