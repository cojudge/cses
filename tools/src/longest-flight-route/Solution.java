import java.io.*;
import java.util.*;

/** Reference solution: Longest Flight Route (CSES 1680). Kahn order + DP over cities reachable from 1. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2], indeg = new int[n + 1];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; indeg[eb[i]]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        int[] q = new int[n], best = new int[n + 1], par = new int[n + 1];
        int head = 0, tail = 0;
        for (int v = 1; v <= n; v++) if (indeg[v] == 0) q[tail++] = v;
        best[1] = 1; // best[v] = cities on longest route 1 -> v, 0 = unreachable
        while (head < tail) {
            int v = q[head++];
            for (int j = start[v]; j < start[v + 1]; j++) {
                int u = adj[j];
                if (best[v] > 0 && best[v] + 1 > best[u]) { best[u] = best[v] + 1; par[u] = v; }
                if (--indeg[u] == 0) q[tail++] = u;
            }
        }
        if (best[n] == 0) { System.out.println("IMPOSSIBLE"); return; }
        int k = best[n];
        int[] route = new int[k];
        for (int v = n, i = k - 1; i >= 0; v = par[v], i--) route[i] = v;
        StringBuilder sb = new StringBuilder();
        sb.append(k).append('\n');
        for (int i = 0; i < k; i++) sb.append(route[i]).append(i == k - 1 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
