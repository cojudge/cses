import java.io.*;
import java.util.*;

/** Reference solution: Fixed Length Walk Queries (CSES 3357). Parity BFS once per distinct query source. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), q = nextInt();
        int[] ea = new int[m], eb = new int[m], deg = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(); eb[i] = nextInt(); deg[ea[i]]++; deg[eb[i]]++; }
        int[] start = new int[n + 2];
        for (int i = 1; i <= n; i++) start[i + 1] = start[i] + deg[i];
        int[] adj = new int[2 * m], fill = start.clone();
        for (int i = 0; i < m; i++) { adj[fill[ea[i]]++] = eb[i]; adj[fill[eb[i]]++] = ea[i]; }
        int[] qa = new int[q], qb = new int[q];
        long[] qx = new long[q];
        int[] cnt = new int[n + 2];
        for (int i = 0; i < q; i++) { qa[i] = nextInt(); qb[i] = nextInt(); qx[i] = nextLong(); cnt[qa[i]]++; }
        // bucket queries by source
        int[] qs = new int[n + 2];
        for (int i = 1; i <= n; i++) qs[i + 1] = qs[i] + cnt[i];
        int[] order = new int[q], pos = qs.clone();
        for (int i = 0; i < q; i++) order[pos[qa[i]]++] = i;
        boolean[] ans = new boolean[q];
        int[] dist = new int[2 * (n + 1)], queue = new int[2 * (n + 1)];
        for (int s = 1; s <= n; s++) {
            if (qs[s] == qs[s + 1]) continue;
            Arrays.fill(dist, -1);
            int h = 0, t = 0;
            dist[2 * s] = 0; queue[t++] = 2 * s;           // state = 2*node + parity
            while (h < t) {
                int st = queue[h++], v = st >> 1, p = st & 1;
                for (int e = start[v]; e < start[v + 1]; e++) {
                    int ns = 2 * adj[e] + (p ^ 1);
                    if (dist[ns] < 0) { dist[ns] = dist[st] + 1; queue[t++] = ns; }
                }
            }
            for (int k = qs[s]; k < qs[s + 1]; k++) {
                int i = order[k];
                int d = dist[2 * qb[i] + (int) (qx[i] & 1)];
                ans[i] = d >= 0 && d <= qx[i];
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) sb.append(ans[i] ? "YES\n" : "NO\n");
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
