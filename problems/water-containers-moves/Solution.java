import java.io.*;
import java.util.ArrayList;
import java.util.List;
import java.util.PriorityQueue;

/** Reference solution: Water Containers Moves (CSES 3213). */
public class Main {
    static final class Edge {
        final int toA, toB, cost;
        final String move;
        Edge(int toA, int toB, int cost, String move) {
            this.toA = toA;
            this.toB = toB;
            this.cost = cost;
            this.move = move;
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int a = nextInt(in);
        int b = nextInt(in);
        int x = nextInt(in);

        if (x > a) {
            System.out.println(-1);
            return;
        }

        // States are (amount in A, amount in B) with both amounts in
        // [0, capacity]. Edges are the six legal moves with weights
        // equal to the amount of water they transfer (positive, so
        // Dijkstra's algorithm applies). Distances are the minimum
        // total transferred water.
        int[][] dist = new int[a + 1][b + 1];
        int[][] prevA = new int[a + 1][b + 1];
        int[][] prevB = new int[a + 1][b + 1];
        String[][] prevMove = new String[a + 1][b + 1];
        for (int i = 0; i <= a; i++) {
            java.util.Arrays.fill(dist[i], Integer.MAX_VALUE);
            java.util.Arrays.fill(prevA[i], -1);
            java.util.Arrays.fill(prevB[i], -1);
        }
        dist[0][0] = 0;
        PriorityQueue<int[]> pq = new PriorityQueue<>((p, q) -> Integer.compare(p[0], q[0]));
        pq.add(new int[] {0, 0, 0});
        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int d = cur[0], ca = cur[1], cb = cur[2];
            if (d != dist[ca][cb]) continue;
            List<Edge> edges = new ArrayList<>(6);
            if (ca < a) edges.add(new Edge(a, cb, a - ca, "FILL A"));
            if (cb < b) edges.add(new Edge(ca, b, b - cb, "FILL B"));
            if (ca > 0) edges.add(new Edge(0, cb, ca, "EMPTY A"));
            if (cb > 0) edges.add(new Edge(ca, 0, cb, "EMPTY B"));
            int pourAB = Math.min(ca, b - cb);
            if (pourAB > 0) edges.add(new Edge(ca - pourAB, cb + pourAB, pourAB, "MOVE A B"));
            int pourBA = Math.min(cb, a - ca);
            if (pourBA > 0) edges.add(new Edge(ca + pourBA, cb - pourBA, pourBA, "MOVE B A"));
            for (Edge e : edges) {
                int nd = d + e.cost;
                if (nd < dist[e.toA][e.toB]) {
                    dist[e.toA][e.toB] = nd;
                    prevA[e.toA][e.toB] = ca;
                    prevB[e.toA][e.toB] = cb;
                    prevMove[e.toA][e.toB] = e.move;
                    pq.add(new int[] {nd, e.toA, e.toB});
                }
            }
        }

        // Any state with ca == x is acceptable; take the cheapest.
        int bestB = -1;
        int best = Integer.MAX_VALUE;
        for (int cb = 0; cb <= b; cb++) {
            if (dist[x][cb] < best) {
                best = dist[x][cb];
                bestB = cb;
            }
        }
        if (bestB == -1 || best == Integer.MAX_VALUE) {
            System.out.println(-1);
            return;
        }

        List<String> moves = new ArrayList<>();
        int ca = x, cb = bestB;
        while (!(ca == 0 && cb == 0)) {
            moves.add(prevMove[ca][cb]);
            int pa = prevA[ca][cb];
            int pb = prevB[ca][cb];
            ca = pa;
            cb = pb;
        }
        java.util.Collections.reverse(moves);

        StringBuilder out = new StringBuilder();
        out.append(moves.size()).append(' ').append(best).append('\n');
        for (String move : moves) out.append(move).append('\n');
        System.out.print(out);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
