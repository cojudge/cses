import java.io.*;
import java.util.*;

/** Reference solution: Monsters (CSES 1194). Multi-source BFS from monsters, then BFS from A. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in), total = n * m, start = -1;
        byte[] g = new byte[total];
        for (int i = 0; i < total; i++) {
            int b = in.read();
            while (b != '.' && b != '#' && b != 'A' && b != 'M') b = in.read();
            g[i] = (byte) b;
            if (b == 'A') start = i;
        }
        final int INF = Integer.MAX_VALUE;
        int[] md = new int[total];
        Arrays.fill(md, INF);
        int[] q = new int[total];
        int head = 0, tail = 0;
        for (int i = 0; i < total; i++) if (g[i] == 'M') { md[i] = 0; q[tail++] = i; }
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        while (head < tail) {
            int c = q[head++], r = c / m, col = c % m;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = col + dc[d];
                if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                int x = nr * m + nc;
                if (g[x] != '#' && md[x] == INF) { md[x] = md[c] + 1; q[tail++] = x; }
            }
        }
        int[] ad = new int[total];
        Arrays.fill(ad, -1);
        byte[] how = new byte[total];
        head = tail = 0;
        ad[start] = 0;
        q[tail++] = start;
        int exit = -1;
        while (head < tail) {
            int c = q[head++], r = c / m, col = c % m;
            if (r == 0 || r == n - 1 || col == 0 || col == m - 1) { exit = c; break; }
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = col + dc[d];
                int x = nr * m + nc;
                if (g[x] != '#' && ad[x] == -1 && ad[c] + 1 < md[x]) { ad[x] = ad[c] + 1; how[x] = (byte) d; q[tail++] = x; }
            }
        }
        if (exit < 0) { System.out.println("NO"); return; }
        char[] letters = {'U', 'D', 'L', 'R'};
        StringBuilder path = new StringBuilder();
        for (int c = exit; c != start; ) {
            int d = how[c];
            path.append(letters[d]);
            c -= dr[d] * m + dc[d];
        }
        path.reverse();
        System.out.print("YES\n" + path.length() + "\n" + path + "\n");
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
