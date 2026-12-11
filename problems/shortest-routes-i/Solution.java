import java.io.*;
import java.util.*;

/** Reference solution: Shortest Routes I (CSES 1671). Dijkstra with a hand-written binary heap. */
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
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], ec = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); ec[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), to = new int[m], w = new int[m];
        for (int i = 0; i < m; i++) { int p = pos[ea[i]]++; to[p] = eb[i]; w[p] = ec[i]; }
        long[] dist = new long[n + 1];
        Arrays.fill(dist, Long.MAX_VALUE);
        hk = new long[m + 1]; hv = new int[m + 1];
        dist[1] = 0;
        push(0, 1);
        while (hs > 0) {
            long d = hk[0]; int v = hv[0];
            pop();
            if (d != dist[v]) continue;
            for (int j = start[v]; j < start[v + 1]; j++) {
                long nd = d + w[j];
                if (nd < dist[to[j]]) { dist[to[j]] = nd; push(nd, to[j]); }
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int v = 1; v <= n; v++) sb.append(dist[v]).append(v == n ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
