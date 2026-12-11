import java.io.*;
import java.util.*;

/** Reference solution: Chess Tournament (CSES 1697), Havel-Hakimi. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] x = new int[n + 1];
        long sum = 0;
        for (int i = 1; i <= n; i++) {
            x[i] = nextInt(in);
            sum += x[i];
        }
        if ((sum & 1L) != 0) {
            System.out.println("IMPOSSIBLE");
            return;
        }

        // Max-heap of (remaining degree, player) for players still
        // needing games. Repeatedly connect a player with the largest
        // remaining degree to the players with the largest remaining
        // degrees (Havel-Hakimi step).
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> p[0] != q[0]
                ? Integer.compare(q[0], p[0]) : Integer.compare(p[1], q[1]));
        for (int i = 1; i <= n; i++) {
            if (x[i] > n - 1) {
                System.out.println("IMPOSSIBLE");
                return;
            }
            if (x[i] > 0) heap.offer(new int[] {x[i], i});
        }

        StringBuilder out = new StringBuilder();
        int games = 0;
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int player = top[1];
            int need = top[0];
            if (need > heap.size()) {
                System.out.println("IMPOSSIBLE");
                return;
            }
            List<int[]> partners = new ArrayList<>();
            for (int i = 0; i < need; i++) {
                int[] partner = heap.poll();
                partner[0]--;
                games++;
                out.append(player).append(' ').append(partner[1]).append('\n');
                if (partner[0] > 0) partners.add(partner);
            }
            heap.addAll(partners);
        }
        System.out.println(games);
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
