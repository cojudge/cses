import java.io.*;
import java.util.*;

/** Reference solution: Giant Pizza (CSES 1684). 2-SAT via iterative Tarjan SCC. */
public class Main {
    static int read(DataInputStream in) throws IOException {
        int b = in.read();
        while (b != '+' && b != '-') b = in.read();
        return b;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in), N = 2 * m;
        // literal node: 2*(x-1) = "x on pizza", 2*(x-1)+1 = "x not on pizza"
        int[] ea = new int[2 * n], eb = new int[2 * n], start = new int[N + 1];
        for (int i = 0; i < n; i++) {
            int s1 = read(in), x1 = nextInt(in), s2 = read(in), x2 = nextInt(in);
            int p = 2 * (x1 - 1) + (s1 == '+' ? 0 : 1), q = 2 * (x2 - 1) + (s2 == '+' ? 0 : 1);
            ea[2 * i] = p ^ 1; eb[2 * i] = q;
            ea[2 * i + 1] = q ^ 1; eb[2 * i + 1] = p;
        }
        int E = 2 * n;
        for (int i = 0; i < E; i++) start[ea[i] + 1]++;
        for (int v = 1; v <= N; v++) start[v] += start[v - 1];
        int[] pos = Arrays.copyOf(start, N + 1), adj = new int[E];
        for (int i = 0; i < E; i++) adj[pos[ea[i]]++] = eb[i];
        int[] idx = new int[N], low = new int[N], comp = new int[N], it = new int[N], call = new int[N], stk = new int[N];
        boolean[] onStk = new boolean[N];
        int timer = 0, comps = 0, sp = 0;
        for (int s = 0; s < N; s++) {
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
                    if (low[v] == idx[v]) { comps++; int w; do { w = stk[--sp]; onStk[w] = false; comp[w] = comps; } while (w != v); }
                }
            }
        }
        // Tarjan numbers components in reverse topological order: smaller id = later in topo order.
        StringBuilder sb = new StringBuilder();
        for (int x = 0; x < m; x++) {
            if (comp[2 * x] == comp[2 * x + 1]) { System.out.println("IMPOSSIBLE"); return; }
            sb.append(comp[2 * x] < comp[2 * x + 1] ? '+' : '-').append(x == m - 1 ? '\n' : ' ');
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
