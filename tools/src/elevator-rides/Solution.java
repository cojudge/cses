import java.io.*;

/** Reference solution: Elevator Rides (CSES 1653). Subset DP storing (rides, last ride weight). */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long x = nextLong();
        long[] w = new long[n];
        for (int i = 0; i < n; i++) w[i] = nextLong();
        int full = 1 << n;
        int[] rides = new int[full];
        long[] last = new long[full];
        rides[0] = 1; last[0] = 0;
        for (int mask = 1; mask < full; mask++) {
            int bestR = Integer.MAX_VALUE; long bestL = Long.MAX_VALUE;
            for (int i = 0; i < n; i++) {
                if ((mask & (1 << i)) == 0) continue;
                int prev = mask ^ (1 << i);
                int r; long l;
                if (last[prev] + w[i] <= x) { r = rides[prev]; l = last[prev] + w[i]; }
                else { r = rides[prev] + 1; l = w[i]; }
                if (r < bestR || (r == bestR && l < bestL)) { bestR = r; bestL = l; }
            }
            rides[mask] = bestR; last[mask] = bestL;
        }
        System.out.println(rides[full - 1]);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
