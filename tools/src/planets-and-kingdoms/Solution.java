import java.io.*;
import java.util.*;

/** Reference solution: Planets and Kingdoms (CSES 1683). Iterative Tarjan SCC. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        int[] idx = new int[n + 1], low = new int[n + 1], comp = new int[n + 1], it = new int[n + 1];
        int[] call = new int[n + 1], stk = new int[n + 1];
        boolean[] onStk = new boolean[n + 1];
        int timer = 0, comps = 0, sp = 0;
        for (int s = 1; s <= n; s++) {
            if (idx[s] != 0) continue;
            int top = 0;
            call[top++] = s;
            idx[s] = low[s] = ++timer; it[s] = start[s]; stk[sp++] = s; onStk[s] = true;
            while (top > 0) {
                int v = call[top - 1];
                if (it[v] < start[v + 1]) {
                    int u = adj[it[v]++];
                    if (idx[u] == 0) {
                        idx[u] = low[u] = ++timer; it[u] = start[u]; stk[sp++] = u; onStk[u] = true;
                        call[top++] = u;
                    } else if (onStk[u]) low[v] = Math.min(low[v], idx[u]);
                } else {
                    top--;
                    if (top > 0) low[call[top - 1]] = Math.min(low[call[top - 1]], low[v]);
                    if (low[v] == idx[v]) {
                        comps++;
                        int w;
                        do { w = stk[--sp]; onStk[w] = false; comp[w] = comps; } while (w != v);
                    }
                }
            }
        }
        StringBuilder sb = new StringBuilder();
        sb.append(comps).append('\n');
        for (int v = 1; v <= n; v++) sb.append(comp[v]).append(v == n ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
