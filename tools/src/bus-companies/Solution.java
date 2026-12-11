import java.io.*;
import java.util.*;

/** Reference solution: Bus Companies (CSES 3158). Bipartite Dijkstra. */
public class Main {
    static final class Edge {
        final int to;
        final int w;

        Edge(int to, int w) {
            this.to = to;
            this.w = w;
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int[] cost = new int[m];
        for (int i = 0; i < m; i++) cost[i] = in.nextInt();

        // Bipartite model: city nodes 0..n-1, company nodes n..n+m-1.
        // City -> company costs the ticket price, company -> city costs 0,
        // so one trip within a company costs exactly its ticket price.
        List<Edge>[] adj = new ArrayList[n + m];
        for (int i = 0; i < n + m; i++) adj[i] = new ArrayList<>();
        for (int company = 0; company < m; company++) {
            int k = in.nextInt();
            int compNode = n + company;
            for (int i = 0; i < k; i++) {
                int city = in.nextInt() - 1;
                adj[city].add(new Edge(compNode, cost[company]));
                adj[compNode].add(new Edge(city, 0));
            }
        }

        long[] dist = new long[n + m];
        Arrays.fill(dist, Long.MAX_VALUE / 4);
        dist[0] = 0;
        PriorityQueue<long[]> pq = new PriorityQueue<>((a, b) -> Long.compare(a[0], b[0]));
        pq.add(new long[]{0, 0});
        while (!pq.isEmpty()) {
            long[] cur = pq.poll();
            long d = cur[0];
            int u = (int) cur[1];
            if (d != dist[u]) continue;
            for (Edge e : adj[u]) {
                long nd = d + e.w;
                if (nd < dist[e.to]) {
                    dist[e.to] = nd;
                    pq.add(new long[]{nd, e.to});
                }
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (i > 0) sb.append(' ');
            sb.append(dist[i]);
        }
        sb.append('\n');
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
