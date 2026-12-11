import java.io.*;
import java.util.*;

/** Reference solution: Flight Routes (CSES 1196). Dijkstra where each city may be settled k times. */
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
        int n = nextInt(in), m = nextInt(in), k = nextInt(in);
        int[] ea = new int[m], eb = new int[m], ec = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); ec[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), to = new int[m], w = new int[m];
        for (int i = 0; i < m; i++) { int p = pos[ea[i]]++; to[p] = eb[i]; w[p] = ec[i]; }
        hk = new long[(long) m * k + 2 > Integer.MAX_VALUE ? Integer.MAX_VALUE : m * k + 2];
        hv = new int[hk.length];
        int[] cnt = new int[n + 1];
        StringBuilder sb = new StringBuilder();
        push(0, 1);
        while (hs > 0 && cnt[n] < k) {
            long d = hk[0]; int v = hv[0];
            pop();
            if (cnt[v] >= k) continue;
            cnt[v]++;
            if (v == n) sb.append(d).append(cnt[n] == k ? '\n' : ' ');
            for (int j = start[v]; j < start[v + 1]; j++) if (cnt[to[j]] < k) push(d + w[j], to[j]);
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
