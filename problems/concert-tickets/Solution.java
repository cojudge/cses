import java.io.*;
import java.util.*;

/** Reference solution: Concert Tickets (CSES 1091). Sorted prices + union-find "next unsold to the left". */
public class Main {
    static int[] parent;

    static int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        int[] h = new int[n];
        for (int i = 0; i < n; i++) h[i] = nextInt(in);
        Arrays.sort(h);
        // index i+1 represents ticket i; index 0 means "none left"
        parent = new int[n + 1];
        for (int i = 0; i <= n; i++) parent[i] = i;
        StringBuilder sb = new StringBuilder();
        for (int j = 0; j < m; j++) {
            int t = nextInt(in);
            int lo = 0, hi = n; // count of prices <= t
            while (lo < hi) { int mid = (lo + hi + 1) >>> 1; if (h[mid - 1] <= t) lo = mid; else hi = mid - 1; }
            int k = find(lo);
            if (k == 0) sb.append(-1).append('\n');
            else { sb.append(h[k - 1]).append('\n'); parent[k] = k - 1; }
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
