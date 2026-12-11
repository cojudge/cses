import java.io.*;
import java.util.*;

/** Reference solution: Message Route (CSES 1667). BFS with parents on a CSR adjacency list. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], deg = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); deg[ea[i]]++; deg[eb[i]]++; }
        int[] start = new int[n + 2];
        for (int v = 1; v <= n; v++) start[v + 1] = start[v] + deg[v];
        int[] pos = start.clone(), adj = new int[2 * m];
        for (int i = 0; i < m; i++) { adj[pos[ea[i]]++] = eb[i]; adj[pos[eb[i]]++] = ea[i]; }
        int[] par = new int[n + 1], queue = new int[n];
        int head = 0, tail = 0;
        par[1] = -1;
        queue[tail++] = 1;
        while (head < tail) {
            int v = queue[head++];
            for (int j = start[v]; j < start[v + 1]; j++) {
                int u = adj[j];
                if (par[u] == 0) { par[u] = v; queue[tail++] = u; }
            }
        }
        if (par[n] == 0) { System.out.println("IMPOSSIBLE"); return; }
        int[] path = new int[n];
        int k = 0;
        for (int v = n; v != -1; v = par[v]) path[k++] = v;
        StringBuilder sb = new StringBuilder();
        sb.append(k).append('\n');
        for (int i = k - 1; i >= 0; i--) sb.append(path[i]).append(i == 0 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
