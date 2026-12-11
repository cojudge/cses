import java.io.*;

/** Reference solution: Counting Divisors (CSES 1713). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] x = new int[n];
        int maxX = 0;
        for (int i = 0; i < n; i++) {
            x[i] = nextInt(in);
            if (x[i] > maxX) maxX = x[i];
        }
        // cnt[v] = number of divisors of v, built sieve-style.
        int[] cnt = new int[maxX + 1];
        for (int d = 1; d <= maxX; d++) {
            for (int m = d; m <= maxX; m += d) cnt[m]++;
        }
        StringBuilder sb = new StringBuilder();
        for (int v : x) sb.append(cnt[v]).append('\n');
        System.out.print(sb);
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
