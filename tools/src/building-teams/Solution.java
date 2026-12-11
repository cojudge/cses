import java.io.*;
import java.util.*;

/** Reference solution: Building Teams (CSES 1668). BFS 2-colouring of every component. */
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
        int[] color = new int[n + 1], queue = new int[n];
        for (int s = 1; s <= n; s++) {
            if (color[s] != 0) continue;
            int head = 0, tail = 0;
            color[s] = 1;
            queue[tail++] = s;
            while (head < tail) {
                int v = queue[head++];
                for (int j = start[v]; j < start[v + 1]; j++) {
                    int u = adj[j];
                    if (color[u] == 0) { color[u] = 3 - color[v]; queue[tail++] = u; }
                    else if (color[u] == color[v]) { System.out.println("IMPOSSIBLE"); return; }
                }
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int v = 1; v <= n; v++) sb.append(color[v]).append(v == n ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
