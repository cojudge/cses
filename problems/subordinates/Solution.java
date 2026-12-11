import java.io.*;
import java.util.*;

/** Reference solution: Subordinates (CSES 1674). Iterative subtree sizes. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        List<Integer>[] children = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) children[i] = new ArrayList<>();
        for (int employee = 2; employee <= n; employee++) {
            int boss = in.nextInt();
            children[boss].add(employee);
        }

        // Preorder from the root, written iteratively so a chain of
        // 200000 employees cannot overflow the call stack.
        int[] order = new int[n];
        int[] stack = new int[n];
        int sp = 0, ord = 0;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            order[ord++] = u;
            for (int v : children[u]) stack[sp++] = v;
        }

        int[] size = new int[n + 1];
        Arrays.fill(size, 1);
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            for (int v : children[u]) size[u] += size[v];
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            if (i > 1) sb.append(' ');
            sb.append(size[i] - 1);  // an employee is not their own subordinate
        }
        sb.append('\n');
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            int val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
