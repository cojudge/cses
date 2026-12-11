import java.io.*;
import java.util.*;

/** Reference solution: Prime Multiples (CSES 2185). Pruned inclusion-exclusion. */
public class Main {
    static long n;
    static long[] a;
    static long answer;

    // Add/subtract floor(n / product) for every subset extending the
    // current product. Primes are sorted ascending, so once the next
    // prime would push the product past n, all later ones would too.
    static void dfs(int start, long product, int taken) {
        for (int i = start; i < a.length; i++) {
            if (product > n / a[i]) break; // product * a[i] would exceed n
            long p = product * a[i];
            long term = n / p;
            if ((taken & 1) == 0) answer += term;
            else answer -= term;
            dfs(i + 1, p, taken + 1);
        }
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        n = nextLong(in);
        int k = nextInt(in);
        a = new long[k];
        for (int i = 0; i < k; i++) a[i] = nextLong(in);
        Arrays.sort(a);
        dfs(0, 1L, 0);
        System.out.println(answer);
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
