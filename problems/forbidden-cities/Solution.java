import java.io.*;
import java.util.*;

/**
 * Reference solution: Forbidden Cities (CSES 1705).
 * Iterative DFS with tin/low; removing c separates exactly the child subtrees v with low[v] >= tin[c]
 * (for the root: every child subtree). Binary lifting finds the child of c whose subtree contains a node.
 */
public class Main {
    static int LOG = 17;
    static int[][] up;
    static int[] tin, tout, low, depth;

    static boolean isAncestor(int u, int v) { return tin[u] <= tin[v] && tout[v] <= tout[u]; }

    // the child of c on the path to v (requires c to be a proper ancestor of v)
    static int childToward(int c, int v) {
        for (int j = LOG - 1; j >= 0; j--) if (depth[v] - (1 << j) > depth[c]) v = up[j][v];
        return v;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), q = nextInt();
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(); eb[i] = nextInt(); start[ea[i] + 1]++; start[eb[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[2 * m], eid = new int[2 * m];
        for (int i = 0; i < m; i++) { adj[pos[ea[i]]] = eb[i]; eid[pos[ea[i]]++] = i; adj[pos[eb[i]]] = ea[i]; eid[pos[eb[i]]++] = i; }
        up = new int[LOG][n + 1];
        tin = new int[n + 1]; tout = new int[n + 1]; low = new int[n + 1]; depth = new int[n + 1];
        int[] it = new int[n + 1], parentEdge = new int[n + 1], stack = new int[n + 1];
        boolean[] seen = new boolean[n + 1];
        int timer = 0, top = 0;
        stack[top++] = 1; seen[1] = true; up[0][1] = 1; parentEdge[1] = -1; tin[1] = low[1] = timer++; it[1] = start[1];
        while (top > 0) {
            int v = stack[top - 1];
            if (it[v] < start[v + 1]) {
                int j = it[v]++, u = adj[j];
                if (eid[j] == parentEdge[v]) continue;
                if (seen[u]) { low[v] = Math.min(low[v], tin[u]); continue; }
                seen[u] = true; up[0][u] = v; depth[u] = depth[v] + 1; parentEdge[u] = eid[j];
                tin[u] = low[u] = timer++; it[u] = start[u];
                stack[top++] = u;
            } else {
                tout[v] = timer++;
                top--;
                if (top > 0) { int p = stack[top - 1]; low[p] = Math.min(low[p], low[v]); }
            }
        }
        for (int j = 1; j < LOG; j++) for (int v = 1; v <= n; v++) up[j][v] = up[j - 1][up[j - 1][v]];
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int a = nextInt(), b = nextInt(), c = nextInt();
            if (a == c || b == c) { sb.append("NO\n"); continue; }
            // component id after removing c: the separated child subtree containing x, or 0 for "the rest"
            int ca = comp(c, a), cb = comp(c, b);
            sb.append(ca == cb ? "YES\n" : "NO\n");
        }
        System.out.print(sb);
    }

    static int comp(int c, int x) {
        if (!isAncestor(c, x)) return 0;
        int child = childToward(c, x);
        boolean root = c == 1;
        return (root || low[child] >= tin[c]) ? child : 0;
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
