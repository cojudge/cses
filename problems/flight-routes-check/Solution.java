import java.io.*;
import java.util.*;

/** Reference solution: Flight Routes Check (CSES 1682). Reachability from city 1 forwards and backwards. */
public class Main {
    static boolean[] reach(int n, int m, int[] from, int[] to) {
        int[] start = new int[n + 2];
        for (int i = 0; i < m; i++) start[from[i] + 1]++;
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[from[i]]++] = to[i];
        boolean[] seen = new boolean[n + 1];
        int[] st = new int[n + 1];
        int top = 0;
        st[top++] = 1;
        seen[1] = true;
        while (top > 0) {
            int v = st[--top];
            for (int j = start[v]; j < start[v + 1]; j++) if (!seen[adj[j]]) { seen[adj[j]] = true; st[top++] = adj[j]; }
        }
        return seen;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] a = new int[m], b = new int[m];
        for (int i = 0; i < m; i++) { a[i] = nextInt(in); b[i] = nextInt(in); }
        boolean[] fw = reach(n, m, a, b), bw = reach(n, m, b, a);
        for (int v = 2; v <= n; v++) {
            if (!fw[v]) { System.out.println("NO\n1 " + v); return; }
            if (!bw[v]) { System.out.println("NO\n" + v + " 1"); return; }
        }
        System.out.println("YES");
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
