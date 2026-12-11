import java.io.*;
import java.util.*;

/** Reference solution: Distinct Routes (CSES 1711). Dinic with unit capacities, then flow decomposition. */
public class Main {
    static int[] head, nxt, to;
    static long[] cap;
    static int ec = 0;
    static int[] level, iter;

    static void addEdge(int a, int b, long c, long rc) {
        to[ec] = b; cap[ec] = c; nxt[ec] = head[a]; head[a] = ec++;
        to[ec] = a; cap[ec] = rc; nxt[ec] = head[b]; head[b] = ec++;
    }

    static boolean bfs(int s, int t, int n) {
        Arrays.fill(level, -1);
        int[] q = new int[n + 1];
        int qh = 0, qt = 0;
        q[qt++] = s; level[s] = 0;
        while (qh < qt) {
            int v = q[qh++];
            for (int e = head[v]; e != -1; e = nxt[e]) if (cap[e] > 0 && level[to[e]] < 0) { level[to[e]] = level[v] + 1; q[qt++] = to[e]; }
        }
        return level[t] >= 0;
    }

    // iterative blocking-flow DFS
    static long dfs(int s, int t, int n) {
        long total = 0;
        int[] stackE = new int[n + 1];
        while (true) {
            int depth = 0, v = s;
            boolean found = false;
            while (true) {
                if (v == t) { found = true; break; }
                boolean adv = false;
                for (; iter[v] != -1; iter[v] = nxt[iter[v]]) {
                    int e = iter[v];
                    if (cap[e] > 0 && level[to[e]] == level[v] + 1) { stackE[depth++] = e; v = to[e]; adv = true; break; }
                }
                if (!adv) {
                    if (depth == 0) break;
                    level[v] = -1; // dead end
                    int e = stackE[--depth];
                    v = to[e ^ 1];
                    iter[v] = nxt[iter[v]];
                }
            }
            if (!found) break;
            long f = Long.MAX_VALUE;
            for (int i = 0; i < depth; i++) f = Math.min(f, cap[stackE[i]]);
            for (int i = 0; i < depth; i++) { cap[stackE[i]] -= f; cap[stackE[i] ^ 1] += f; }
            total += f;
        }
        return total;
    }

    static long maxflow(int s, int t, int n) {
        level = new int[n + 1]; iter = new int[n + 1];
        long flow = 0;
        while (bfs(s, t, n)) {
            System.arraycopy(head, 0, iter, 0, n + 1);
            flow += dfs(s, t, n);
        }
        return flow;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        head = new int[n + 1]; Arrays.fill(head, -1);
        nxt = new int[2 * m]; to = new int[2 * m]; cap = new long[2 * m];
        for (int i = 0; i < m; i++) { int a = nextInt(in), b = nextInt(in); addEdge(a, b, 1, 0); }
        long k = maxflow(1, n, n);
        // forward edge e (even) carries flow iff cap[e] == 0; consume them walking from 1
        boolean[] usedE = new boolean[2 * m];
        StringBuilder sb = new StringBuilder();
        sb.append(k).append('\n');
        int[] path = new int[m + 2];
        for (long d = 0; d < k; d++) {
            int len = 0, v = 1;
            path[len++] = 1;
            while (v != n) {
                int e = head[v];
                while ((e & 1) != 0 || cap[e] != 0 || usedE[e]) e = nxt[e];
                usedE[e] = true;
                v = to[e];
                path[len++] = v;
            }
            sb.append(len).append('\n');
            for (int i = 0; i < len; i++) sb.append(path[i]).append(i == len - 1 ? '\n' : ' ');
        }
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
