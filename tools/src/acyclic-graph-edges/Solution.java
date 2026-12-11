import java.io.*;

/** Reference solution: Acyclic Graph Edges (CSES 1756). Orient by vertex order. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            // Orient every edge from the smaller label to the larger one.
            // Labels strictly increase along directed paths, so the
            // resulting directed graph cannot contain a cycle.
            if (a < b) {
                sb.append(a).append(' ').append(b).append('\n');
            } else {
                sb.append(b).append(' ').append(a).append('\n');
            }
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
