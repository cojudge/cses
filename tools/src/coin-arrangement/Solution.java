import java.io.*;
import java.util.Comparator;
import java.util.PriorityQueue;

/**
 * Reference solution: Coin Arrangement (CSES 2180).
 *
 * Slope-trick DP over columns. The state after a column is the net
 * top-row flow x across the cut to the next column (the bottom-row
 * flow is then forced by the column prefix surplus). The DP value
 * f(x) is convex piecewise-linear, maintained by two heaps.
 */
public class Main {
    static final class SlopeTrick {
        PriorityQueue<Long> low = new PriorityQueue<>(Comparator.reverseOrder());
        PriorityQueue<Long> high = new PriorityQueue<>();
        long addLow = 0;
        long addHigh = 0;
        long best = 0;

        void addAbs(long a) {
            low.offer(a - addLow);
            high.offer(a - addHigh);
            long mx = low.poll() + addLow;
            long mn = high.poll() + addHigh;
            if (mx > mn) {
                best += mx - mn;
                low.offer(mn - addLow);
                high.offer(mx - addHigh);
            } else {
                low.offer(mx - addLow);
                high.offer(mn - addHigh);
            }
        }

        // Inf-convolution with |x - z|: keep only the innermost
        // breakpoint on each side (slopes clamp to [-1, 1]).
        void clamp() {
            if (!low.isEmpty()) {
                long mx = low.poll() + addLow;
                low.clear();
                low.offer(mx - addLow);
            }
            if (!high.isEmpty()) {
                long mn = high.poll() + addHigh;
                high.clear();
                high.offer(mn - addHigh);
            }
        }

        void shift(long t) {
            addLow += t;
            addHigh += t;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        long[] top = new long[n];
        long[] bottom = new long[n];
        for (int i = 0; i < n; i++) top[i] = nextLong(in);
        for (int i = 0; i < n; i++) bottom[i] = nextLong(in);

        // Fictitious boundary flows before the first column cost
        // 2|x|; the first column's inf-convolution then acts exactly
        // like fixing the incoming flow to zero.
        SlopeTrick st = new SlopeTrick();
        st.addAbs(0);
        st.addAbs(0);
        long prefixSurplus = 0;
        for (int j = 0; j < n; j++) {
            long t = top[j] - 1;
            long b = bottom[j] - 1;
            prefixSurplus += t + b;
            st.clamp();
            st.shift(t);
            st.addAbs(0);
            st.addAbs(prefixSurplus);
        }
        System.out.println(st.best);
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
