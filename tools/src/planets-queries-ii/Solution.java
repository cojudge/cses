import java.io.*;
import java.util.*;

/** Reference solution: Planets Queries II (CSES 1160). Cycle positions + Euler tour of the in-trees. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), q = nextInt(in);
        int[] t = new int[n + 1];
        for (int i = 1; i <= n; i++) t[i] = nextInt(in);
        // 1) cycles
        int[] cyc = new int[n + 1], cpos = new int[n + 1], clen = new int[n + 1]; // cyc = cycle id (0 = tree planet)
        byte[] state = new byte[n + 1];
        int[] path = new int[n + 1];
        int cycles = 0;
        for (int s = 1; s <= n; s++) {
            if (state[s] != 0) continue;
            int len = 0, v = s;
            while (state[v] == 0) { state[v] = 1; path[len++] = v; v = t[v]; }
            if (state[v] == 1) {
                cycles++;
                int from = len - 1;
                while (path[from] != v) from--;
                int L = len - from;
                for (int i = from; i < len; i++) { cyc[path[i]] = cycles; cpos[path[i]] = i - from; clen[path[i]] = L; }
            }
            for (int i = 0; i < len; i++) state[path[i]] = 2;
        }
        // 2) reversed forest of tree planets, rooted at cycle planets
        int[] cstart = new int[n + 2];
        for (int v = 1; v <= n; v++) if (cyc[v] == 0) cstart[t[v] + 1]++;
        for (int v = 1; v <= n + 1; v++) cstart[v] += cstart[v - 1];
        int[] cp = cstart.clone(), child = new int[n];
        for (int v = 1; v <= n; v++) if (cyc[v] == 0) child[cp[t[v]]++] = v;
        int[] depth = new int[n + 1], root = new int[n + 1], tin = new int[n + 1], tout = new int[n + 1], it = new int[n + 1], st = new int[n + 1];
        int timer = 0;
        for (int r = 1; r <= n; r++) {
            if (cyc[r] == 0) continue;
            int top = 0;
            st[top++] = r;
            root[r] = r; depth[r] = 0; tin[r] = timer++; it[r] = cstart[r];
            while (top > 0) {
                int v = st[top - 1];
                if (it[v] == cstart[v + 1]) { tout[v] = timer - 1; top--; continue; }
                int u = child[it[v]++];
                root[u] = r; depth[u] = depth[v] + 1; tin[u] = timer++; it[u] = cstart[u];
                st[top++] = u;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int a = nextInt(in), b = nextInt(in);
            long ans = -1;
            int ra = root[a];
            if (cyc[b] == 0) {
                if (root[b] == ra && tin[b] <= tin[a] && tin[a] <= tout[b]) ans = depth[a] - depth[b];
            } else if (cyc[ra] == cyc[b]) {
                ans = depth[a] + ((cpos[b] - cpos[ra]) % clen[b] + clen[b]) % clen[b];
            }
            sb.append(ans).append('\n');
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
