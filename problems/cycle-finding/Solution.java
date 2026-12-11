import java.io.*;
import java.util.*;

/** Reference solution: Cycle Finding (CSES 1197). Bellman-Ford from a virtual source (all distances 0). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] a = new int[m], b = new int[m];
        long[] c = new long[m];
        for (int i = 0; i < m; i++) { a[i] = nextInt(in); b[i] = nextInt(in); c[i] = nextInt(in); }
        long[] dist = new long[n + 1];
        int[] pred = new int[n + 1];
        int last = -1;
        for (int round = 0; round < n; round++) {
            last = -1;
            for (int i = 0; i < m; i++) {
                if (dist[a[i]] + c[i] < dist[b[i]]) { dist[b[i]] = dist[a[i]] + c[i]; pred[b[i]] = a[i]; last = b[i]; }
            }
            if (last == -1) break;
        }
        if (last == -1) { System.out.println("NO"); return; }
        int x = last;
        for (int i = 0; i < n; i++) x = pred[x];
        ArrayList<Integer> cyc = new ArrayList<>();
        int v = x;
        do { cyc.add(v); v = pred[v]; } while (v != x);
        cyc.add(x);
        StringBuilder sb = new StringBuilder("YES\n");
        for (int i = cyc.size() - 1; i >= 0; i--) sb.append(cyc.get(i)).append(i == 0 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
