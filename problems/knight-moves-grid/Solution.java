import java.io.*;
import java.util.*;

/** Reference solution: Knight Moves Grid (CSES 3217). */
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

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        int[] dist = new int[n * n];
        Arrays.fill(dist, -1);
        int[] queue = new int[n * n];
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = 0;
        int[] dr = {1, 2, -1, -2, 1, 2, -1, -2}, dc = {2, 1, 2, 1, -2, -1, -2, -1};
        while (head < tail) {
            int cur = queue[head++], r = cur / n, c = cur % n;
            for (int k = 0; k < 8; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && dist[nr * n + nc] < 0) {
                    dist[nr * n + nc] = dist[cur] + 1;
                    queue[tail++] = nr * n + nc;
                }
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) sb.append(dist[r * n + c]).append(c == n - 1 ? '\n' : ' ');
        }
        PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
        out.print(sb);
        out.flush();
    }
}
