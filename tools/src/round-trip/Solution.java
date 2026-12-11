import java.io.*;
import java.util.*;

/** Reference solution: Round Trip (CSES 1669). Iterative DFS; a non-parent visited neighbour closes a cycle. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], deg = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); deg[ea[i]]++; deg[eb[i]]++; }
        int[] start = new int[n + 2];
        for (int v = 1; v <= n; v++) start[v + 1] = start[v] + deg[v];
        int[] pos = start.clone(), adj = new int[2 * m];
        for (int i = 0; i < m; i++) { adj[pos[ea[i]]++] = eb[i]; adj[pos[eb[i]]++] = ea[i]; }
        int[] par = new int[n + 1], it = new int[n + 1], stack = new int[n + 1];
        boolean[] seen = new boolean[n + 1];
        for (int s = 1; s <= n; s++) {
            if (seen[s]) continue;
            int top = 0;
            stack[top++] = s;
            seen[s] = true;
            par[s] = 0;
            it[s] = start[s];
            while (top > 0) {
                int v = stack[top - 1];
                if (it[v] == start[v + 1]) { top--; continue; }
                int u = adj[it[v]++];
                if (u == par[v]) continue;
                if (seen[u]) {
                    // u is an ancestor of v on the stack (undirected DFS has no cross edges)
                    StringBuilder sb = new StringBuilder();
                    int k = 2;
                    for (int x = v; x != u; x = par[x]) k++;
                    sb.append(k).append('\n').append(u);
                    int[] list = new int[k];
                    int c = 0;
                    for (int x = v; x != u; x = par[x]) list[c++] = x;
                    for (int i = c - 1; i >= 0; i--) sb.append(' ').append(list[i]);
                    sb.append(' ').append(u).append('\n');
                    System.out.print(sb);
                    return;
                }
                seen[u] = true;
                par[u] = v;
                it[u] = start[u];
                stack[top++] = u;
            }
        }
        System.out.println("IMPOSSIBLE");
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
