import java.io.*;

/** Reference solution: Counting Coprime Pairs (CSES 2417). Möbius inversion. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int maxX = 0;
        int[] x = new int[n];
        for (int i = 0; i < n; i++) {
            x[i] = nextInt(in);
            if (x[i] > maxX) maxX = x[i];
        }
        int[] freq = new int[maxX + 1];
        for (int v : x) freq[v]++;

        // Möbius function by a linear sieve.
        int[] mu = new int[maxX + 1];
        int[] primes = new int[maxX + 1];
        boolean[] composite = new boolean[maxX + 1];
        int primeCount = 0;
        mu[1] = 1;
        for (int i = 2; i <= maxX; i++) {
            if (!composite[i]) { primes[primeCount++] = i; mu[i] = -1; }
            for (int j = 0; j < primeCount; j++) {
                long v = 1L * i * primes[j];
                if (v > maxX) break;
                composite[(int) v] = true;
                if (i % primes[j] == 0) { mu[(int) v] = 0; break; }
                mu[(int) v] = -mu[i];
            }
        }

        // cnt[d] = number of array values divisible by d (sieve over multiples).
        long answer = 0;
        for (int d = 1; d <= maxX; d++) {
            if (mu[d] == 0) continue;
            long cnt = 0;
            for (int m = d; m <= maxX; m += d) cnt += freq[m];
            answer += mu[d] * (cnt * (cnt - 1) / 2);
        }
        System.out.println(answer);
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
