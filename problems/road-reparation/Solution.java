import java.io.*;
import java.util.*;

/** Reference solution: Road Reparation (CSES 1675). Prim's algorithm with a lazy binary heap. */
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
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); ec[i] = nextInt(in); start[ea[i] + 1]++; start[eb[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), to = new int[2 * m], w = new int[2 * m];
        for (int i = 0; i < m; i++) {
            int p = pos[ea[i]]++; to[p] = eb[i]; w[p] = ec[i];
            p = pos[eb[i]]++; to[p] = ea[i]; w[p] = ec[i];
        }
        hk = new long[2 * m + 2]; hv = new int[2 * m + 2];
        boolean[] in_ = new boolean[n + 1];
        long total = 0;
        int taken = 0;
        push(0, 1);
        while (hs > 0) {
            long c = hk[0]; int v = hv[0];
            pop();
            if (in_[v]) continue;
            in_[v] = true; taken++; total += c;
            for (int j = start[v]; j < start[v + 1]; j++) if (!in_[to[j]]) push(w[j], to[j]);
        }
        System.out.println(taken == n ? String.valueOf(total) : "IMPOSSIBLE");
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
