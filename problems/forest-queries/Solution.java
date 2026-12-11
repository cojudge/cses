import java.io.*;

/** Reference solution: Forest Queries (CSES 1652). 2D prefix sums. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int q = in.nextInt();
        int[][] pref = new int[n + 1][n + 1];
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                int tree = in.nextNonWhitespace() == '*' ? 1 : 0;
                pref[i][j] = tree + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) {
            int y1 = in.nextInt(), x1 = in.nextInt();
            int y2 = in.nextInt(), x2 = in.nextInt();
            int ans = pref[y2][x2] - pref[y1 - 1][x2] - pref[y2][x1 - 1] + pref[y1 - 1][x1 - 1];
            sb.append(ans).append('\n');
        }
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            int val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }

        char nextNonWhitespace() throws IOException {
            int c;
            do { c = in.read(); } while (c == ' ' || c == '\n' || c == '\r' || c == '\t');
            return (char) c;
        }
    }
}
