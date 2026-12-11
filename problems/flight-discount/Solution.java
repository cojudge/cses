import java.io.*;
import java.util.*;

/** Reference solution: Flight Discount (CSES 1195). dist from 1 + reverse dist to n, try halving each flight. */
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

    static long[] dijkstra(int n, int[] start, int[] to, int[] w, int src) {
        long[] dist = new long[n + 1];
        Arrays.fill(dist, Long.MAX_VALUE);
        hs = 0;
        dist[src] = 0;
        push(0, src);
        while (hs > 0) {
            long d = hk[0]; int v = hv[0];
            pop();
            if (d != dist[v]) continue;
            for (int j = start[v]; j < start[v + 1]; j++) {
                long nd = d + w[j];
                if (nd < dist[to[j]]) { dist[to[j]] = nd; push(nd, to[j]); }
            }
        }
        return dist;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], ec = new int[m];
        int[] fs = new int[n + 2], rs = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); ec[i] = nextInt(in); fs[ea[i] + 1]++; rs[eb[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) { fs[v] += fs[v - 1]; rs[v] += rs[v - 1]; }
        int[] fp = fs.clone(), rp = rs.clone(), ft = new int[m], fw = new int[m], rt = new int[m], rw = new int[m];
        for (int i = 0; i < m; i++) {
            int p = fp[ea[i]]++; ft[p] = eb[i]; fw[p] = ec[i];
            p = rp[eb[i]]++; rt[p] = ea[i]; rw[p] = ec[i];
        }
        hk = new long[m + 1]; hv = new int[m + 1];
        long[] d1 = dijkstra(n, fs, ft, fw, 1), dn = dijkstra(n, rs, rt, rw, n);
        long best = Long.MAX_VALUE;
        for (int i = 0; i < m; i++) {
            if (d1[ea[i]] == Long.MAX_VALUE || dn[eb[i]] == Long.MAX_VALUE) continue;
            best = Math.min(best, d1[ea[i]] + ec[i] / 2 + dn[eb[i]]);
        }
        System.out.println(best);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
