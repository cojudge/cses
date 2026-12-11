import java.io.*;

/** Reference solution: Book Shop II (CSES 1159). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int x = nextInt(in);
        int[] h = new int[n];
        int[] s = new int[n];
        int[] k = new int[n];
        for (int i = 0; i < n; i++) h[i] = nextInt(in);
        for (int i = 0; i < n; i++) s[i] = nextInt(in);
        for (int i = 0; i < n; i++) k[i] = nextInt(in);

        // Binary splitting: a book available in c copies (capped by
        // what the budget allows) is replaced by bundles of
        // 1, 2, 4, ... copies. Every number of copies between 0 and c
        // is a sum of distinct bundle sizes, so the bounded knapsack
        // becomes an ordinary 0/1 knapsack over at most ~17 bundles
        // per book.
        int[] dp = new int[x + 1];
        for (int i = 0; i < n; i++) {
            int copies = Math.min(k[i], x / h[i]);
            int bundle = 1;
            while (copies > 0) {
                int take = Math.min(bundle, copies);
                int weight = take * h[i];
                int value = take * s[i];
                for (int w = x - weight; w >= 0; w--) {
                    int promoted = dp[w] + value;
                    if (promoted > dp[w + weight]) dp[w + weight] = promoted;
                }
                copies -= take;
                bundle <<= 1;
            }
        }
        System.out.println(dp[x]);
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
