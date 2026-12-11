import java.io.*;
import java.util.*;

/** Reference solution: Graph Girth (CSES 1707). Per-edge BFS. */
public class Main {
    static final class Edge {
        final int to;
        final int id;

        Edge(int to, int id) {
            this.to = to;
            this.id = id;
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Edge>[] adj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) adj[i] = new ArrayList<>();
        int[] eu = new int[m];
        int[] ev = new int[m];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            eu[i] = a;
            ev[i] = b;
            adj[a].add(new Edge(b, i));
            adj[b].add(new Edge(a, i));
        }

        final int INF = 1000000000;
        int answer = INF;
        int[] dist = new int[n + 1];
        int[] queue = new int[Math.max(n, 1)];
        for (int eid = 0; eid < m; eid++) {
            int src = eu[eid];
            int dst = ev[eid];
            if (src == dst) {
                answer = Math.min(answer, 1);
                continue;
            }
            Arrays.fill(dist, -1);
            int qh = 0, qt = 0;
            dist[src] = 0;
            queue[qt++] = src;
            boolean found = false;
            while (qh < qt && !found) {
                int u = queue[qh++];
                if (dist[u] + 2 >= answer) break;
                for (Edge e : adj[u]) {
                    if (e.id == eid || dist[e.to] != -1) continue;
                    dist[e.to] = dist[u] + 1;
                    if (e.to == dst) {
                        answer = Math.min(answer, dist[e.to] + 1);
                        found = true;
                        break;
                    }
                    queue[qt++] = e.to;
                }
            }
            if (answer == 3) break;
        }

        System.out.print((answer == INF ? -1 : answer) + "\n");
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
