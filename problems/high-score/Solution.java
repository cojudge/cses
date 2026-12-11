import java.io.*;
import java.util.*;

/** Reference solution: High Score (CSES 1673). Bellman-Ford for max score + reachability filters. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] a = new int[m], b = new int[m];
        long[] x = new long[m];
        for (int i = 0; i < m; i++) { a[i] = nextInt(in); b[i] = nextInt(in); x[i] = nextInt(in); }
        boolean[] fromStart = reach(n, m, a, b, 1), toEnd = reach(n, m, b, a, n);
        final long NEG = Long.MIN_VALUE / 4;
        long[] best = new long[n + 1];
        Arrays.fill(best, NEG);
        best[1] = 0;
        for (int round = 0; round < n; round++) {
            boolean changed = false;
            for (int i = 0; i < m; i++) {
                if (best[a[i]] == NEG) continue;
                long v = best[a[i]] + x[i];
                if (v > best[b[i]]) {
                    best[b[i]] = v;
                    changed = true;
                    if (round == n - 1 && fromStart[b[i]] && toEnd[b[i]]) { System.out.println(-1); return; }
                }
            }
            if (!changed) break;
        }
        System.out.println(best[n]);
    }

    static boolean[] reach(int n, int m, int[] from, int[] to, int s) {
        int[] start = new int[n + 2];
        for (int i = 0; i < m; i++) start[from[i] + 1]++;
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[from[i]]++] = to[i];
        boolean[] seen = new boolean[n + 1];
        int[] st = new int[n + 1];
        int top = 0;
        st[top++] = s;
        seen[s] = true;
        while (top > 0) {
            int v = st[--top];
            for (int j = start[v]; j < start[v + 1]; j++) if (!seen[adj[j]]) { seen[adj[j]] = true; st[top++] = adj[j]; }
        }
        return seen;
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
