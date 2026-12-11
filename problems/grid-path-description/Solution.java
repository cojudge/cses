import java.io.*;
import java.util.*;

/** Reference solution: Grid Path Description (CSES 1625). */
public class Main {

    // Fast input: tokens separated by whitespace.
    static final DataInputStream IN = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static int peek() throws IOException { return IN.read(); }
    static String next() throws IOException {
        int b = IN.read();
        while (b != -1 && b <= ' ') b = IN.read();
        StringBuilder sb = new StringBuilder();
        while (b > ' ') { sb.append((char) b); b = IN.read(); }
        return sb.toString();
    }
    static long nextLong() throws IOException {
        int b = IN.read();
        while (b != '-' && (b < '0' || b > '9')) b = IN.read();
        boolean neg = b == '-';
        if (neg) b = IN.read();
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = IN.read(); }
        return neg ? -r : r;
    }
    static int nextInt() throws IOException { return (int) nextLong(); }

    static char[] desc;
    static boolean[][] vis = new boolean[9][9];
    static int count = 0;
    static final int[] DR = {-1, 1, 0, 0}, DC = {0, 0, -1, 1};
    static final char[] DCH = {'U', 'D', 'L', 'R'};
    static void go(int r, int c, int step) {
        if (r == 7 && c == 1) { if (step == 48) count++; return; }
        if (step == 48) return;
        if (vis[r - 1][c] && vis[r + 1][c] && !vis[r][c - 1] && !vis[r][c + 1]) return;
        if (vis[r][c - 1] && vis[r][c + 1] && !vis[r - 1][c] && !vis[r + 1][c]) return;
        char want = desc[step];
        for (int k = 0; k < 4; k++) {
            if (want != '?' && want != DCH[k]) continue;
            int nr = r + DR[k], nc = c + DC[k];
            if (vis[nr][nc]) continue;
            vis[nr][nc] = true;
            go(nr, nc, step + 1);
            vis[nr][nc] = false;
        }
    }
    public static void main(String[] args) throws IOException {
        desc = next().toCharArray();
        for (int i = 0; i < 9; i++) vis[0][i] = vis[8][i] = vis[i][0] = vis[i][8] = true;
        vis[1][1] = true;
        go(1, 1, 0);
        System.out.println(count);
    }
}
