import java.io.*;
import java.util.*;

/** Reference solution: Police Chase (CSES 1695). Dinic on unit undirected edges, then residual reachability. */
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
        int[] ea = new int[m], eb = new int[m];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); addEdge(ea[i], eb[i], 1, 1); }
        long f = maxflow(1, n, n);
        // residual reachability from 1
        boolean[] side = new boolean[n + 1];
        int[] st = new int[n + 1];
        int top = 0;
        st[top++] = 1; side[1] = true;
        while (top > 0) {
            int v = st[--top];
            for (int e = head[v]; e != -1; e = nxt[e]) if (cap[e] > 0 && !side[to[e]]) { side[to[e]] = true; st[top++] = to[e]; }
        }
        StringBuilder sb = new StringBuilder();
        sb.append(f).append('\n');
        for (int i = 0; i < m; i++) if (side[ea[i]] != side[eb[i]]) sb.append(ea[i]).append(' ').append(eb[i]).append('\n');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
