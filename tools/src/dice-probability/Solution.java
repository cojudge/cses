import java.io.*;
import java.util.Locale;

/** Reference solution: Dice Probability (CSES 1725). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int a = nextInt(in);
        int b = nextInt(in);

        // dp[s] = probability that the throws so far sum to s.
        double[] dp = new double[6 * n + 1];
        dp[0] = 1.0;
        for (int throwIdx = 0; throwIdx < n; throwIdx++) {
            double[] ndp = new double[6 * n + 1];
            for (int s = 0; s <= 6 * throwIdx; s++) {
                if (dp[s] == 0.0) continue;
                double share = dp[s] / 6.0;
                for (int d = 1; d <= 6; d++) ndp[s + d] += share;
            }
            dp = ndp;
        }
        double prob = 0.0;
        for (int s = a; s <= b; s++) prob += dp[s];
        System.out.printf(Locale.US, "%.6f%n", prob);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read(), sign = 1;
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            if (b == '-') sign = -1;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r * sign;
    }
}
