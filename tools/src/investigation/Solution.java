import java.io.*;
import java.util.*;

/** Reference solution: Investigation (CSES 1202). Dijkstra, then DP over the shortest-path DAG in distance order. */
public class Main {
    static long[] hk;
    static int[] hv;
    static int hs = 0;

    static void push(long k, int v) {
        int i = hs++;
        while (i > 0) { int p = (i - 1) >> 1; if (hk[p] <= k) break; hk[i] = hk[p]; hv[i] = hv[p]; i = p; }
        hk[i] = k; hv[i] = v;
    }

    static void pop() {
        long k = hk[--hs]; int v = hv[hs], i = 0;
        while (true) {
            int c = 2 * i + 1;
            if (c >= hs) break;
            if (c + 1 < hs && hk[c + 1] < hk[c]) c++;
            if (hk[c] >= k) break;
            hk[i] = hk[c]; hv[i] = hv[c]; i = c;
        }
        hk[i] = k; hv[i] = v;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        final long MOD = 1_000_000_007L;
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], ec = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); ec[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), to = new int[m], w = new int[m];
        for (int i = 0; i < m; i++) { int p = pos[ea[i]]++; to[p] = eb[i]; w[p] = ec[i]; }
        long[] dist = new long[n + 1];
        Arrays.fill(dist, Long.MAX_VALUE);
        hk = new long[m + 1]; hv = new int[m + 1];
        int[] order = new int[n];
        int cnt = 0;
        dist[1] = 0;
        push(0, 1);
        boolean[] done = new boolean[n + 1];
        while (hs > 0) {
            long d = hk[0]; int v = hv[0];
            pop();
            if (done[v]) continue;
            done[v] = true;
            order[cnt++] = v;
            for (int j = start[v]; j < start[v + 1]; j++) {
                long nd = d + w[j];
                if (nd < dist[to[j]]) { dist[to[j]] = nd; push(nd, to[j]); }
            }
        }
        // settle order is non-decreasing in dist and prices are positive, so it is a topological order of tight edges
        long[] ways = new long[n + 1];
        int[] mn = new int[n + 1], mx = new int[n + 1];
        Arrays.fill(mn, Integer.MAX_VALUE);
        ways[1] = 1; mn[1] = 0; mx[1] = 0;
        for (int i = 0; i < cnt; i++) {
            int v = order[i];
            for (int j = start[v]; j < start[v + 1]; j++) {
                int u = to[j];
                if (dist[v] + w[j] != dist[u]) continue;
                ways[u] = (ways[u] + ways[v]) % MOD;
                mn[u] = Math.min(mn[u], mn[v] + 1);
                mx[u] = Math.max(mx[u], mx[v] + 1);
            }
        }
        System.out.println(dist[n] + " " + ways[n] + " " + mn[n] + " " + mx[n]);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
