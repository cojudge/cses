import java.io.*;
import java.util.*;

/** Reference solution: Mail Delivery (CSES 1691). Iterative Hierholzer on an undirected graph. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; start[eb[i] + 1]++; }
        for (int v = 1; v <= n; v++) if ((start[v + 1] & 1) != 0) { System.out.println("IMPOSSIBLE"); return; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), to = new int[2 * m], id = new int[2 * m];
        for (int i = 0; i < m; i++) {
            int p = pos[ea[i]]++; to[p] = eb[i]; id[p] = i;
            p = pos[eb[i]]++; to[p] = ea[i]; id[p] = i;
        }
        boolean[] used = new boolean[m];
        int[] it = new int[n + 1];
        for (int v = 1; v <= n; v++) it[v] = start[v];
        int[] stack = new int[m + 1], route = new int[m + 1];
        int top = 0, len = 0;
        stack[top++] = 1;
        while (top > 0) {
            int v = stack[top - 1];
            while (it[v] < start[v + 1] && used[id[it[v]]]) it[v]++;
            if (it[v] == start[v + 1]) { route[len++] = v; top--; }
            else { used[id[it[v]]] = true; stack[top++] = to[it[v]]; it[v]++; }
        }
        if (len != m + 1) { System.out.println("IMPOSSIBLE"); return; }
        StringBuilder sb = new StringBuilder();
        for (int i = len - 1; i >= 0; i--) sb.append(route[i]).append(i == 0 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
