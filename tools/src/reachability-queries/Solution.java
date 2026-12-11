import java.io.*;
import java.util.*;

/** Reference solution: Reachability Queries (CSES 2143). Tarjan SCC + 64-component blocks of reachability masks. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), q = nextInt();
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(); eb[i] = nextInt(); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        // iterative Tarjan; component ids come out in reverse topological order (sinks first)
        int[] idx = new int[n + 1], low = new int[n + 1], comp = new int[n + 1], it = new int[n + 1], call = new int[n + 1], stk = new int[n + 1];
        boolean[] onStk = new boolean[n + 1];
        int timer = 0, comps = 0, sp = 0;
        for (int s = 1; s <= n; s++) {
            if (idx[s] != 0) continue;
            int top = 0;
            call[top++] = s; idx[s] = low[s] = ++timer; it[s] = start[s]; stk[sp++] = s; onStk[s] = true;
            while (top > 0) {
                int v = call[top - 1];
                if (it[v] < start[v + 1]) {
                    int u = adj[it[v]++];
                    if (idx[u] == 0) { idx[u] = low[u] = ++timer; it[u] = start[u]; stk[sp++] = u; onStk[u] = true; call[top++] = u; }
                    else if (onStk[u]) low[v] = Math.min(low[v], idx[u]);
                } else {
                    top--;
                    if (top > 0) low[call[top - 1]] = Math.min(low[call[top - 1]], low[v]);
                    if (low[v] == idx[v]) { int w; do { w = stk[--sp]; onStk[w] = false; comp[w] = comps; } while (w != v); comps++; }
                }
            }
        }
        // condensation adjacency (component -> components), edges go to smaller ids
        int[] cs = new int[comps + 1];
        for (int i = 0; i < m; i++) if (comp[ea[i]] != comp[eb[i]]) cs[comp[ea[i]] + 1]++;
        for (int c = 1; c <= comps; c++) cs[c] += cs[c - 1];
        int[] cp = cs.clone(), cadj = new int[m];
        for (int i = 0; i < m; i++) if (comp[ea[i]] != comp[eb[i]]) cadj[cp[comp[ea[i]]]++] = comp[eb[i]];
        int[] qa = new int[q], qb = new int[q];
        for (int i = 0; i < q; i++) { qa[i] = comp[nextInt()]; qb[i] = comp[nextInt()]; }
        // bucket queries by the block of their target component
        int blocks = (comps + 63) / 64;
        int[] bs = new int[blocks + 1];
        for (int i = 0; i < q; i++) bs[qb[i] / 64 + 1]++;
        for (int b = 1; b <= blocks; b++) bs[b] += bs[b - 1];
        int[] bp = bs.clone(), byBlock = new int[q];
        for (int i = 0; i < q; i++) byBlock[bp[qb[i] / 64]++] = i;
        boolean[] ans = new boolean[q];
        long[] mask = new long[comps];
        for (int b = 0; b < blocks; b++) {
            if (bs[b] == bs[b + 1]) continue;
            int lo = b * 64;
            for (int c = 0; c < comps; c++) { // increasing id = successors first
                long mk = (c >= lo && c < lo + 64) ? 1L << (c - lo) : 0L;
                for (int j = cs[c]; j < cs[c + 1]; j++) mk |= mask[cadj[j]];
                mask[c] = mk;
            }
            for (int j = bs[b]; j < bs[b + 1]; j++) { int i = byBlock[j]; ans[i] = (mask[qa[i]] >>> (qb[i] - lo) & 1) != 0; }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) sb.append(ans[i] ? "YES\n" : "NO\n");
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
