import java.io.*;
import java.util.*;

/** Reference solution: Sum of Four Squares (CSES 3355). */
public class Main {
    static int isqrt(int x) {
        int r = (int) Math.sqrt(x);
        while ((r + 1) * (r + 1) <= x) r++;
        while (r * r > x) r--;
        return r;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        int[] queries = new int[t];
        int maxN = 0;
        for (int i = 0; i < t; i++) {
            queries[i] = nextInt(in);
            if (queries[i] > maxN) maxN = queries[i];
        }

        // rep[s] packs a pair (x, y) with x*x + y*y = s as (x << 12) | y
        // (x, y <= 3162 < 4096), or -1 if s is not a sum of two squares.
        int[] rep = new int[maxN + 1];
        Arrays.fill(rep, -1);
        int lim = isqrt(maxN);
        for (int x = 0; x <= lim; x++) {
            int rem = maxN - x * x;
            int ymax = isqrt(rem);
            for (int y = 0; y <= ymax; y++) {
                int s = x * x + y * y;
                if (rep[s] == -1) rep[s] = (x << 12) | y;
            }
        }

        StringBuilder out = new StringBuilder();
        for (int n : queries) {
            boolean done = false;
            for (int a = isqrt(n); a >= 0 && !done; a--) {
                int remA = n - a * a;
                for (int b = isqrt(remA); b >= 0; b--) {
                    int rest = remA - b * b;
                    int code = (rest <= maxN) ? rep[rest] : -1;
                    if (code != -1) {
                        int x = code >> 12;
                        int y = code & 4095;
                        out.append(a).append(' ').append(b).append(' ')
                           .append(x).append(' ').append(y).append('\n');
                        done = true;
                        break;
                    }
                }
            }
            if (!done) throw new IllegalStateException("no representation for " + n);
        }
        System.out.print(out);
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
