import java.io.*;
import java.util.*;

/** Reference solution: Collecting Numbers II (CSES 2217). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }
    static int n;
    static int[] pos, arr;

    // 1 if value v and v+1 are "out of order" (v+1 is to the left of v)
    static int bad(int v) {
        return (v >= 1 && v < n && pos[v + 1] < pos[v]) ? 1 : 0;
    }

    public static void main(String[] args) throws IOException {
        n = ni();
        int m = ni();
        arr = new int[n + 1];
        pos = new int[n + 2];
        for (int i = 1; i <= n; i++) { arr[i] = ni(); pos[arr[i]] = i; }
        int rounds = 1;
        for (int v = 1; v < n; v++) rounds += bad(v);
        StringBuilder sb = new StringBuilder();
        while (m-- > 0) {
            int a = ni(), b = ni();
            int u = arr[a], w = arr[b];
            int[] touched = {u - 1, u, w - 1, w};
            for (int i = 0; i < 4; i++) {
                boolean seen = false;
                for (int j = 0; j < i; j++) if (touched[j] == touched[i]) seen = true;
                if (!seen) rounds -= bad(touched[i]);
            }
            arr[a] = w; arr[b] = u;
            pos[w] = a; pos[u] = b;
            for (int i = 0; i < 4; i++) {
                boolean seen = false;
                for (int j = 0; j < i; j++) if (touched[j] == touched[i]) seen = true;
                if (!seen) rounds += bad(touched[i]);
            }
            sb.append(rounds).append('\n');
        }
        System.out.print(sb);
    }
}
