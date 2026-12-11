import java.io.*;
import java.util.Arrays;

/** Reference solution: Swap Game (CSES 1670). */
public class Main {
    static final int[] FACT = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880};

    // Factorial rank of a permutation of 0..8.
    static int rank(int[] a) {
        int avail = (1 << 9) - 1;
        int rank = 0;
        for (int i = 0; i < 9; i++) {
            int v = a[i];
            rank += Integer.bitCount(avail & ((1 << v) - 1)) * FACT[8 - i];
            avail &= ~(1 << v);
        }
        return rank;
    }

    static long pack(int[] a) {
        long packed = 0;
        for (int i = 0; i < 9; i++) packed |= (long) a[i] << (4 * i);
        return packed;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int[] start = new int[9];
        for (int i = 0; i < 9; i++) start[i] = nextInt(in) - 1;

        // Adjacent cell pairs on the 3x3 grid.
        int[][] edges = new int[12][2];
        int e = 0;
        for (int r = 0; r < 3; r++) {
            for (int c = 0; c < 3; c++) {
                int id = r * 3 + c;
                if (c + 1 < 3) edges[e++] = new int[] {id, id + 1};
                if (r + 1 < 3) edges[e++] = new int[] {id, id + 3};
            }
        }

        // BFS from the sorted grid over all 9! permutations.
        int[] dist = new int[FACT[9]];
        Arrays.fill(dist, -1);
        long[] queue = new long[FACT[9]];
        int[] target = {0, 1, 2, 3, 4, 5, 6, 7, 8};
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = pack(target);
        int[] digits = new int[9];
        while (head < tail) {
            long packed = queue[head++];
            for (int i = 0; i < 9; i++) digits[i] = (int) ((packed >> (4 * i)) & 15);
            int d = dist[rank(digits)];
            for (int[] edge : edges) {
                int u = edge[0], v = edge[1];
                int tmp = digits[u];
                digits[u] = digits[v];
                digits[v] = tmp;
                int nr = rank(digits);
                if (dist[nr] == -1) {
                    dist[nr] = d + 1;
                    queue[tail++] = pack(digits);
                }
                tmp = digits[u];
                digits[u] = digits[v];
                digits[v] = tmp;
            }
        }

        System.out.println(dist[rank(start)]);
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
