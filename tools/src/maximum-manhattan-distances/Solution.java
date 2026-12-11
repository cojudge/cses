import java.io.*;

/** Reference solution: Maximum Manhattan Distances (CSES 3410). Extremes of x+y, x-y. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        long minSum = Long.MAX_VALUE, maxSum = Long.MIN_VALUE;
        long minDiff = Long.MAX_VALUE, maxDiff = Long.MIN_VALUE;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            long x = in.nextLong(), y = in.nextLong();
            long sum = x + y;
            long diff = x - y;
            minSum = Math.min(minSum, sum);
            maxSum = Math.max(maxSum, sum);
            minDiff = Math.min(minDiff, diff);
            maxDiff = Math.max(maxDiff, diff);
            long diameter = Math.max(maxSum - minSum, maxDiff - minDiff);
            sb.append(diameter).append('\n');
        }
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
