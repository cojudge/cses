import java.io.*;
import java.util.Comparator;
import java.util.PriorityQueue;

/** Reference solution: Increasing Array II (CSES 2132), slope trick. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);

        // Slope trick for f(b) = min cost of a non-decreasing prefix
        // ending with value b. low (max-heap) and high (min-heap) hold
        // the breakpoints; best is the minimum value of f. Adding
        // |b - x| and then taking the prefix minimum (clearing high)
        // enforces the next element being at least the previous one.
        PriorityQueue<Long> low = new PriorityQueue<>(Comparator.reverseOrder());
        PriorityQueue<Long> high = new PriorityQueue<>();
        long best = 0;
        for (int i = 0; i < n; i++) {
            long x = nextLong(in);
            high.clear();
            low.offer(x);
            high.offer(x);
            long mx = low.poll();
            long mn = high.poll();
            if (mx > mn) {
                best += mx - mn;
                low.offer(mn);
                high.offer(mx);
            } else {
                low.offer(mx);
                high.offer(mn);
            }
        }
        System.out.println(best);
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
