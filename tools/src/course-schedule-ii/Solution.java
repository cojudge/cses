import java.io.*;
import java.util.*;

/** Reference solution: Course Schedule II (CSES 1757). Backward max-heap Kahn. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Integer>[] predecessors = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) predecessors[i] = new ArrayList<>();
        int[] outRemaining = new int[n + 1];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt(), b = in.nextInt();  // a before b
            predecessors[b].add(a);
            outRemaining[a]++;
        }

        // Build the schedule backwards. A course with no remaining
        // successors can be placed last among the undecided courses;
        // always placing the largest such course last keeps the
        // positions of courses 1, 2, ... as small as possible.
        PriorityQueue<Integer> sinks = new PriorityQueue<>(Comparator.reverseOrder());
        for (int i = 1; i <= n; i++) {
            if (outRemaining[i] == 0) sinks.add(i);
        }
        int[] answer = new int[n];
        int pos = n - 1;
        while (!sinks.isEmpty()) {
            int u = sinks.poll();
            answer[pos--] = u;
            for (int p : predecessors[u]) {
                if (--outRemaining[p] == 0) sinks.add(p);
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (i > 0) sb.append(' ');
            sb.append(answer[i]);
        }
        sb.append('\n');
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
