import java.io.*;
import java.util.*;

/** Reference solution: Shortest Routes II (CSES 1672). Floyd-Warshall on a flat long matrix. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in), q = nextInt(in);
        final long INF = Long.MAX_VALUE / 4;
        long[][] d = new long[n][n];
        for (int i = 0; i < n; i++) { Arrays.fill(d[i], INF); d[i][i] = 0; }
        for (int i = 0; i < m; i++) {
            int a = nextInt(in) - 1, b = nextInt(in) - 1;
            long c = nextInt(in);
            if (c < d[a][b]) { d[a][b] = c; d[b][a] = c; }
        }
        for (int k = 0; k < n; k++) {
            long[] dk = d[k];
            for (int i = 0; i < n; i++) {
                long[] di = d[i];
                long dik = di[k];
                if (dik >= INF) continue;
                for (int j = 0; j < n; j++) {
                    long v = dik + dk[j];
                    if (v < di[j]) di[j] = v;
                }
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int a = nextInt(in) - 1, b = nextInt(in) - 1;
            sb.append(d[a][b] >= INF ? -1 : d[a][b]).append('\n');
        }
        System.out.print(sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
