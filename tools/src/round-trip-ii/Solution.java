import java.io.*;
import java.util.*;

/** Reference solution: Round Trip II (CSES 1678). Iterative three-colour DFS on a directed graph. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        byte[] state = new byte[n + 1]; // 0 new, 1 on stack, 2 done
        int[] it = new int[n + 1], stack = new int[n + 1];
        for (int s = 1; s <= n; s++) {
            if (state[s] != 0) continue;
            int top = 0;
            stack[top++] = s;
            state[s] = 1;
            it[s] = start[s];
            while (top > 0) {
                int v = stack[top - 1];
                if (it[v] == start[v + 1]) { state[v] = 2; top--; continue; }
                int u = adj[it[v]++];
                if (state[u] == 1) {
                    int i = top - 1;
                    while (stack[i] != u) i--;
                    StringBuilder sb = new StringBuilder();
                    sb.append(top - i + 1).append('\n');
                    for (int j = i; j < top; j++) sb.append(stack[j]).append(' ');
                    sb.append(u).append('\n');
                    System.out.print(sb);
                    return;
                }
                if (state[u] == 0) { state[u] = 1; it[u] = start[u]; stack[top++] = u; }
            }
        }
        System.out.println("IMPOSSIBLE");
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
