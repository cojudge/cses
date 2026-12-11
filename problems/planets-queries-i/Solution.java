import java.io.*;
import java.util.*;

/** Reference solution: Planets Queries I (CSES 1750). Binary lifting with 30 levels. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), q = nextInt(in);
        final int LOG = 30;
        int[][] up = new int[LOG][n + 1];
        for (int i = 1; i <= n; i++) up[0][i] = nextInt(in);
        for (int j = 1; j < LOG; j++) {
            int[] prev = up[j - 1], cur = up[j];
            for (int i = 1; i <= n; i++) cur[i] = prev[prev[i]];
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int x = nextInt(in), k = nextInt(in);
            for (int j = 0; j < LOG; j++) if ((k >> j & 1) != 0) x = up[j][x];
            sb.append(x).append('\n');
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
