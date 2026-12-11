import java.io.*;
import java.util.*;

/** Reference solution: Course Schedule (CSES 1679). Kahn's algorithm. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] ea = new int[m], eb = new int[m], start = new int[n + 2], indeg = new int[n + 1];
        for (int i = 0; i < m; i++) { ea[i] = nextInt(in); eb[i] = nextInt(in); start[ea[i] + 1]++; indeg[eb[i]]++; }
        for (int v = 1; v <= n + 1; v++) start[v] += start[v - 1];
        int[] pos = start.clone(), adj = new int[m];
        for (int i = 0; i < m; i++) adj[pos[ea[i]]++] = eb[i];
        int[] q = new int[n];
        int head = 0, tail = 0;
        for (int v = 1; v <= n; v++) if (indeg[v] == 0) q[tail++] = v;
        while (head < tail) {
            int v = q[head++];
            for (int j = start[v]; j < start[v + 1]; j++) if (--indeg[adj[j]] == 0) q[tail++] = adj[j];
        }
        if (tail < n) { System.out.println("IMPOSSIBLE"); return; }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) sb.append(q[i]).append(i == n - 1 ? '\n' : ' ');
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
