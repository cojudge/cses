import java.io.*;
import java.util.*;

/** Reference solution: Parcel Delivery (CSES 2121). Min-cost flow with SPFA shortest augmenting paths. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), m = nextInt(), k = nextInt();
        int[] head = new int[n + 1], nxt = new int[2 * m], to = new int[2 * m], cap = new int[2 * m], cost = new int[2 * m];
        Arrays.fill(head, -1);
        int ec = 0;
        for (int i = 0; i < m; i++) {
            int a = nextInt(), b = nextInt(), r = nextInt(), c = nextInt();
            to[ec] = b; cap[ec] = r; cost[ec] = c; nxt[ec] = head[a]; head[a] = ec++;
            to[ec] = a; cap[ec] = 0; cost[ec] = -c; nxt[ec] = head[b]; head[b] = ec++;
        }
        long total = 0;
        int sent = 0;
        long[] dist = new long[n + 1];
        int[] via = new int[n + 1];
        boolean[] inq = new boolean[n + 1];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        while (sent < k) {
            Arrays.fill(dist, Long.MAX_VALUE);
            dist[1] = 0; q.add(1); inq[1] = true;
            while (!q.isEmpty()) {
                int v = q.poll(); inq[v] = false;
                for (int e = head[v]; e != -1; e = nxt[e])
                    if (cap[e] > 0 && dist[v] + cost[e] < dist[to[e]]) {
                        dist[to[e]] = dist[v] + cost[e]; via[to[e]] = e;
                        if (!inq[to[e]]) { inq[to[e]] = true; q.add(to[e]); }
                    }
            }
            if (dist[n] == Long.MAX_VALUE) break;
            int push = k - sent;
            for (int v = n; v != 1; v = to[via[v] ^ 1]) push = Math.min(push, cap[via[v]]);
            for (int v = n; v != 1; v = to[via[v] ^ 1]) { cap[via[v]] -= push; cap[via[v] ^ 1] += push; }
            sent += push;
            total += (long) push * dist[n];
        }
        System.out.println(sent < k ? -1 : total);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
