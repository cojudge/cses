import java.io.*;

/** Reference solution: Knight Moves Queries (CSES 3218). */
public class Main {
    // BFS distances from the corner for tiny coordinates, indexed by
    // zero-based coordinates (symmetric table).
    static final int[][] SMALL = {
        {0, 3, 2, 3, 2, 3, 4, 5, 4},
        {3, 4, 1, 2, 3, 4, 3, 4, 5},
        {2, 1, 4, 3, 2, 3, 4, 5, 4},
        {3, 2, 3, 2, 3, 4, 3, 4, 5},
        {2, 3, 2, 3, 4, 3, 4, 5, 4},
        {3, 4, 3, 4, 3, 4, 5, 4, 5},
        {4, 3, 4, 3, 4, 5, 4, 5, 6},
        {5, 4, 5, 4, 5, 4, 5, 6, 5},
        {4, 5, 4, 5, 4, 5, 6, 5, 6}
    };

    static long knightDistance(long x, long y) {
        // Zero-based coordinates from the corner (1, 1).
        long a = x - 1;
        long b = y - 1;
        if (b > a) {
            long t = a;
            a = b;
            b = t;
        }
        // a >= b now.
        if (a <= 8) return SMALL[(int) a][(int) b];
        long d = Math.max((a + 1) / 2, (a + b + 2) / 3);
        if (((d - (a + b)) & 1L) != 0) d++;
        return d;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            long x = nextLong(in);
            long y = nextLong(in);
            out.append(knightDistance(x, y)).append('\n');
        }
        System.out.print(out);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int bb = in.read();
        while (bb < '0' || bb > '9') {
            if (bb < 0) return r;
            bb = in.read();
        }
        while (bb >= '0' && bb <= '9') { r = r * 10 + (bb - '0'); bb = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
