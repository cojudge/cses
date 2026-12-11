import java.io.*;
import java.util.*;

/** Reference solution: Nearest Shops (CSES 3303). BFS over (city, shop) pairs, each city settled by <= 2 shops. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), k = nextInt();
        int[] shops = new int[k];
        for (int i = 0; i < k; i++) shops[i] = nextInt();
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(); eb[i] = nextInt(); start[ea[i] + 1]++; start[eb[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[2 * m];
        for (int i = 0; i < m; i++) { adj[pos[ea[i]]++] = eb[i]; adj[pos[eb[i]]++] = ea[i]; }
        int[] src1 = new int[n + 1], d1 = new int[n + 1], d2 = new int[n + 1];
        Arrays.fill(d1, -1); Arrays.fill(d2, -1);
        int[] qv = new int[2 * n + 1], qs = new int[2 * n + 1], qd = new int[2 * n + 1];
        int head = 0, tail = 0;
        for (int s : shops) { src1[s] = s; d1[s] = 0; qv[tail] = s; qs[tail] = s; qd[tail++] = 0; }
        while (head < tail) {
            int v = qv[head], s = qs[head], d = qd[head++];
            for (int j = start[v]; j < start[v + 1]; j++) {
                int u = adj[j];
                if (d1[u] == -1) { d1[u] = d + 1; src1[u] = s; qv[tail] = u; qs[tail] = s; qd[tail++] = d + 1; }
                else if (d2[u] == -1 && src1[u] != s) { d2[u] = d + 1; qv[tail] = u; qs[tail] = s; qd[tail++] = d + 1; }
            }
        }
        boolean[] hasShop = new boolean[n + 1];
        for (int s : shops) hasShop[s] = true;
        StringBuilder sb = new StringBuilder();
        for (int v = 1; v <= n; v++) sb.append(hasShop[v] ? d2[v] : d1[v]).append(v == n ? '\n' : ' ');
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
