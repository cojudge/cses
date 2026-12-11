import java.io.*;
import java.util.*;

/** Reference solution: Download Speed (CSES 1694). Dinic's algorithm with 64-bit capacities. */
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
        for (int i = 0; i < m; i++) { int a = nextInt(in), b = nextInt(in), c = nextInt(in); addEdge(a, b, c, 0); }
        System.out.println(n == 1 ? 0 : maxflow(1, n, n));
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
