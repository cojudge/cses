import java.io.*;

/** Reference solution: Cyclic Array (CSES 1191). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        long k = nextLong(in);
        long[] x = new long[n];
        for (int i = 0; i < n; i++) x[i] = nextLong(in);

        int nn = 2 * n;
        long[] pref = new long[nn + 1];
        for (int i = 0; i < nn; i++) pref[i + 1] = pref[i] + x[i % n];

        // nxt[i] = farthest exclusive end reachable from i within sum k
        // (two pointers; all values are positive).
        int[] nxt = new int[nn + 1];
        int r = 0;
        for (int i = 0; i < nn; i++) {
            if (r < i) r = i;
            while (r < nn && pref[r + 1] - pref[i] <= k) r++;
            nxt[i] = r;
        }
        nxt[nn] = nn;

        int log = 20;
        int[][] up = new int[log][nn + 1];
        for (int i = 0; i <= nn; i++) up[0][i] = nxt[i];
        for (int j = 1; j < log; j++) {
            for (int i = 0; i <= nn; i++) {
                up[j][i] = up[j - 1][up[j - 1][i]];
            }
        }

        // From each start s, jump greedily (longest segments first,
        // optimal for a fixed start since all values are positive)
        // until covering n elements; take the minimum over starts.
        int answer = n;
        for (int s = 0; s < n; s++) {
            int position = s;
            int target = s + n;
            int cnt = 0;
            for (int j = log - 1; j >= 0; j--) {
                if (up[j][position] < target) {
                    position = up[j][position];
                    cnt += 1 << j;
                }
            }
            if (position < target) cnt++;
            if (cnt < answer) answer = cnt;
        }
        System.out.println(answer);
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

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
