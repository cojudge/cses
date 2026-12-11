import java.io.*;
import java.util.*;

/** Reference solution: School Excursion (CSES 1706). */
public class Main {
    static int find(int[] parent, int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int m = nextInt(in);
        int[] parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        for (int i = 0; i < m; i++) {
            int a = nextInt(in);
            int b = nextInt(in);
            int ra = find(parent, a);
            int rb = find(parent, b);
            if (ra != rb) {
                if (size[ra] < size[rb]) {
                    int t = ra;
                    ra = rb;
                    rb = t;
                }
                parent[rb] = ra;
                size[ra] += size[rb];
            }
        }

        int[] compSize = new int[n + 1];
        for (int i = 1; i <= n; i++) compSize[find(parent, i)]++;

        // Subset sums of component sizes via a bitset, shifted by
        // each component size in turn.
        int words = (n + 64) / 64;
        long[] bits = new long[words];
        bits[0] = 1L;
        for (int i = 1; i <= n; i++) {
            int s = compSize[i];
            if (s == 0) continue;
            int wordShift = s / 64;
            int bitShift = s % 64;
            for (int w = words - 1; w >= 0; w--) {
                long value = 0;
                int src = w - wordShift;
                if (src >= 0) value = bits[src] << bitShift;
                if (bitShift != 0 && src - 1 >= 0) value |= bits[src - 1] >>> (64 - bitShift);
                bits[w] |= value;
            }
        }

        StringBuilder out = new StringBuilder(n);
        for (int i = 1; i <= n; i++) {
            boolean set = ((bits[i / 64] >> (i % 64)) & 1L) != 0;
            out.append(set ? '1' : '0');
        }
        System.out.println(out);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
