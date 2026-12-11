import java.io.*;
import java.util.*;

/** Reference solution: Coin Collector (CSES 1686). Tarjan SCC, then DP over components (reverse topological ids). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        long[] coins = new long[n + 1];
        for (int i = 1; i <= n; i++) coins[i] = nextInt(in);
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        int[] idx = new int[n + 1], low = new int[n + 1], comp = new int[n + 1], it = new int[n + 1], call = new int[n + 1], stk = new int[n + 1];
        boolean[] onStk = new boolean[n + 1];
        int timer = 0, comps = 0, sp = 0;
        long[] total = new long[n + 1];
        for (int s = 1; s <= n; s++) {
            if (idx[s] != 0) continue;
            int top = 0;
            call[top++] = s;
            idx[s] = low[s] = ++timer; it[s] = start[s]; stk[sp++] = s; onStk[s] = true;
            while (top > 0) {
                int v = call[top - 1];
                if (it[v] < start[v + 1]) {
                    int u = adj[it[v]++];
                    if (idx[u] == 0) { idx[u] = low[u] = ++timer; it[u] = start[u]; stk[sp++] = u; onStk[u] = true; call[top++] = u; }
                    else if (onStk[u]) low[v] = Math.min(low[v], idx[u]);
                } else {
                    top--;
                    if (top > 0) low[call[top - 1]] = Math.min(low[call[top - 1]], low[v]);
                    if (low[v] == idx[v]) { comps++; int w; do { w = stk[--sp]; onStk[w] = false; comp[w] = comps; total[comps] += coins[w]; } while (w != v); }
                }
            }
        }
        // Tarjan ids: every edge between components goes from a larger id to a smaller id.
        int[] cstart = new int[comps + 2];
        for (int i = 0; i < m; i++) if (comp[ea[i]] != comp[eb[i]]) cstart[comp[ea[i]] + 1]++;
        for (int c = 1; c <= comps + 1; c++) cstart[c] += cstart[c - 1];
        int[] cp = cstart.clone(), cadj = new int[m];
        for (int i = 0; i < m; i++) if (comp[ea[i]] != comp[eb[i]]) cadj[cp[comp[ea[i]]]++] = comp[eb[i]];
        long[] best = new long[comps + 1];
        long ans = 0;
        for (int c = 1; c <= comps; c++) {
            long b = 0;
            for (int j = cstart[c]; j < cstart[c + 1]; j++) b = Math.max(b, best[cadj[j]]);
            best[c] = b + total[c];
            ans = Math.max(ans, best[c]);
        }
        System.out.println(ans);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
