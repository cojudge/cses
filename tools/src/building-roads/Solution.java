import java.io.*;
import java.util.*;

/** Reference solution: Building Roads (CSES 1666). Union-find; link every other component to city 1's. */
public class Main {
    static int[] parent;

    static int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        parent = new int[n + 1];
        for (int i = 0; i <= n; i++) parent[i] = i;
        for (int i = 0; i < m; i++) {
            int a = find(nextInt(in)), b = find(nextInt(in));
            if (a != b) parent[a] = b;
        }
        StringBuilder sb = new StringBuilder();
        int k = 0;
        for (int v = 2; v <= n; v++) {
            int a = find(1), b = find(v);
            if (a != b) { parent[b] = a; k++; sb.append(1).append(' ').append(v).append('\n'); }
        }
        System.out.print(k + "\n" + sb);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
