import java.io.*;
import java.util.Arrays;

/** Reference solution: Pyramid Array (CSES 1747). */
public class Main {
    static final class Fenwick {
        final int[] bit;
        Fenwick(int n) {
            bit = new int[n + 1];
        }
        void add(int idx, int delta) {
            for (int i = idx + 1; i < bit.length; i += i & -i) bit[i] += delta;
        }
        // Number of inserted positions strictly before pos.
        int queryBefore(int pos) {
            int sum = 0;
            for (int i = pos; i > 0; i -= i & -i) sum += bit[i];
            return sum;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] x = new int[n];
        for (int i = 0; i < n; i++) x[i] = nextInt(in);

        // Order positions by increasing value. For the element of
        // rank i, larger elements split into those before it and
        // those after it in the initial array; putting it on the
        // left side of the pyramid costs the former count and on
        // the right side the latter, independently per element.
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        final int[] values = x;
        Arrays.sort(order, (a, b) -> Integer.compare(values[a], values[b]));

        Fenwick bit = new Fenwick(n);
        long answer = 0;
        for (int i = n - 1; i >= 0; i--) {
            int pos = order[i];
            int before = bit.queryBefore(pos);
            int larger = n - 1 - i;
            int after = larger - before;
            answer += Math.min(before, after);
            bit.add(pos, 1);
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
