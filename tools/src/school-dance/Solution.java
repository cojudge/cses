import java.io.*;
import java.util.*;

/** Reference solution: School Dance (CSES 1696). Hopcroft-Karp with iterative DFS. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in), k = nextInt(in);
        int[] ea = new int[k], eb = new int[k], start = new int[n + 2];
        for (int i = 0; i < k; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[k];
        for (int i = 0; i < k; i++) adj[pos[ea[i]]++] = eb[i];
        int[] matchB = new int[n + 1], matchG = new int[m + 1], dist = new int[n + 1], it = new int[n + 1];
        int[] q = new int[n + 1], stack = new int[n + 1];
        final int INF = Integer.MAX_VALUE;
        int result = 0;
        while (true) {
            // BFS layers from free boys
            int qh = 0, qt = 0;
            for (int b = 1; b <= n; b++) { if (matchB[b] == 0) { dist[b] = 0; q[qt++] = b; } else dist[b] = INF; }
            boolean found = false;
            while (qh < qt) {
                int b = q[qh++];
                for (int j = start[b]; j < start[b + 1]; j++) {
                    int g = adj[j], b2 = matchG[g];
                    if (b2 == 0) found = true;
                    else if (dist[b2] == INF) { dist[b2] = dist[b] + 1; q[qt++] = b2; }
                }
            }
            if (!found) break;
            for (int b = 1; b <= n; b++) it[b] = start[b];
            for (int s = 1; s <= n; s++) {
                if (matchB[s] != 0) continue;
                int top = 0;
                stack[top++] = s;
                boolean aug = false;
                while (top > 0 && !aug) {
                    int b = stack[top - 1];
                    if (it[b] == start[b + 1]) { dist[b] = INF; top--; continue; }
                    int g = adj[it[b]], b2 = matchG[g];
                    if (b2 == 0) {
                        aug = true;
                    } else if (dist[b2] == dist[b] + 1) {
                        stack[top++] = b2;
                    } else it[b]++;
                }
                if (aug) {
                    // flip along the stack: boy stack[i] takes the girl at it[stack[i]]
                    for (int i = top - 1; i >= 0; i--) {
                        int b = stack[i], g = adj[it[b]];
                        matchB[b] = g; matchG[g] = b;
                    }
                    result++;
                }
            }
        }
        StringBuilder sb = new StringBuilder();
        sb.append(result).append('\n');
        for (int b = 1; b <= n; b++) if (matchB[b] != 0) sb.append(b).append(' ').append(matchB[b]).append('\n');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
