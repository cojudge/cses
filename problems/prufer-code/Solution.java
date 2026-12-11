import java.io.*;
import java.util.*;

/** Reference solution: Prüfer Code (CSES 1134). Smallest-leaf decoding with a heap. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int[] code = new int[Math.max(n - 2, 0)];
        int[] degree = new int[n + 1];
        Arrays.fill(degree, 1);
        for (int i = 0; i < code.length; i++) {
            code[i] = in.nextInt();
            degree[code[i]]++;
        }

        PriorityQueue<Integer> leaves = new PriorityQueue<>();
        for (int i = 1; i <= n; i++) {
            if (degree[i] == 1) leaves.add(i);
        }

        StringBuilder sb = new StringBuilder();
        for (int c : code) {
            int leaf = leaves.poll();
            sb.append(leaf).append(' ').append(c).append('\n');
            degree[leaf]--;
            if (--degree[c] == 1) leaves.add(c);
        }
        int a = leaves.poll();
        int b = leaves.poll();
        sb.append(a).append(' ').append(b).append('\n');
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
