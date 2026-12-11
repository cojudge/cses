import java.io.*;
import java.util.*;

/** Reference solution: Distinct Routes II (CSES 2130). Unit-capacity, unit-cost min-cost flow (SPFA) + decomposition. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), k = nextInt();
        int[] head = new int[n + 1], nxt = new int[2 * m], to = new int[2 * m], cap = new int[2 * m], cost = new int[2 * m];
        Arrays.fill(head, -1);
        int ec = 0;
        for (int i = 0; i < m; i++) {
            int a = nextInt(), b = nextInt();
            to[ec] = b; cap[ec] = 1; cost[ec] = 1; nxt[ec] = head[a]; head[a] = ec++;
            to[ec] = a; cap[ec] = 0; cost[ec] = -1; nxt[ec] = head[b]; head[b] = ec++;
        }
        int[] dist = new int[n + 1], via = new int[n + 1];
        boolean[] inq = new boolean[n + 1];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int flow = 0;
        long total = 0;
        while (flow < k) {
            Arrays.fill(dist, Integer.MAX_VALUE);
            dist[1] = 0; q.add(1); inq[1] = true;
            while (!q.isEmpty()) {
                int v = q.poll(); inq[v] = false;
                for (int e = head[v]; e != -1; e = nxt[e])
                    if (cap[e] > 0 && dist[v] + cost[e] < dist[to[e]]) {
                        dist[to[e]] = dist[v] + cost[e]; via[to[e]] = e;
                        if (!inq[to[e]]) { inq[to[e]] = true; q.add(to[e]); }
                    }
            }
            if (dist[n] == Integer.MAX_VALUE) break;
            for (int v = n; v != 1; v = to[via[v] ^ 1]) { cap[via[v]]--; cap[via[v] ^ 1]++; }
            flow++;
            total += dist[n];
        }
        if (flow < k) { System.out.println(-1); return; }
        StringBuilder sb = new StringBuilder();
        sb.append(total).append('\n');
        boolean[] used = new boolean[2 * m];
        int[] path = new int[m + 2];
        for (int d = 0; d < k; d++) {
            int len = 0, v = 1;
            path[len++] = 1;
            while (v != n) {
                int e = head[v];
                while ((e & 1) == 1 || cap[e] != 0 || used[e]) e = nxt[e];
                used[e] = true;
                v = to[e];
                path[len++] = v;
            }
            sb.append(len).append('\n');
            for (int i = 0; i < len; i++) sb.append(path[i]).append(i == len - 1 ? '\n' : ' ');
        }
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
