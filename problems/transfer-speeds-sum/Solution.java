import java.io.*;
import java.util.*;

/** Reference solution: Transfer Speeds Sum (CSES 3111). Kruskal-style merging from the fastest connection. */
public class Main {
    static int[] parent, size;

    static int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long[] key = new long[n - 1];
        int[] ea = new int[n - 1], eb = new int[n - 1];
        for (int i = 0; i < n - 1; i++) {
            ea[i] = nextInt(); eb[i] = nextInt();
            key[i] = ((long) nextInt() << 20) | i; // sort by speed, remember the edge index
        }
        Arrays.sort(key);
        parent = new int[n + 1]; size = new int[n + 1];
        for (int i = 0; i <= n; i++) { parent[i] = i; size[i] = 1; }
        long total = 0;
        for (int t = n - 2; t >= 0; t--) { // fastest first
            int i = (int) (key[t] & ((1 << 20) - 1));
            long x = key[t] >> 20;
            int a = find(ea[i]), b = find(eb[i]);
            total += x * size[a] * size[b];
            if (size[a] < size[b]) { int tmp = a; a = b; b = tmp; }
            parent[b] = a; size[a] += size[b];
        }
        System.out.println(total);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
