import java.io.*;
import java.util.*;

/** Reference solution: Movie Festival Queries (CSES 1664). Greedy successor of each movie + binary lifting. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt(), q = nextInt();
        final int T = 1_000_001, LOG = 18;
        int[] s = new int[n + 1], e = new int[n + 1];
        for (int i = 0; i < n; i++) { s[i] = nextInt(); e[i] = nextInt(); }
        e[n] = Integer.MAX_VALUE; // sentinel "no movie"
        // bestMovie[t] = movie with the smallest end among movies starting at time >= t
        int[] bestMovie = new int[T + 2];
        Arrays.fill(bestMovie, n);
        for (int i = 0; i < n; i++) if (e[i] < e[bestMovie[s[i]]]) bestMovie[s[i]] = i;
        for (int t = T; t >= 1; t--) if (e[bestMovie[t + 1]] < e[bestMovie[t]]) bestMovie[t] = bestMovie[t + 1];
        int[][] up = new int[LOG][n + 1];
        for (int i = 0; i < n; i++) up[0][i] = bestMovie[e[i]];
        up[0][n] = n;
        for (int j = 1; j < LOG; j++) for (int i = 0; i <= n; i++) up[j][i] = up[j - 1][up[j - 1][i]];
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < q; t++) {
            int a = nextInt(), b = nextInt();
            int cur = bestMovie[a], cnt = 0;
            if (e[cur] <= b) {
                cnt = 1;
                for (int j = LOG - 1; j >= 0; j--) if (e[up[j][cur]] <= b) { cur = up[j][cur]; cnt += 1 << j; }
            }
            sb.append(cnt).append('\n');
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
