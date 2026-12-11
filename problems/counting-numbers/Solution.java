import java.io.*;

/** Reference solution: Counting Numbers (CSES 2220). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        long a = nextLong(in);
        long b = nextLong(in);
        System.out.println(countUpto(b) - countUpto(a - 1));
    }

    // Number of integers in [0, x] with no two adjacent digits equal.
    // Digit DP over position, previous digit (10 = none yet / leading
    // zeros), started flag and the tight flag against x's digits.
    static long countUpto(long x) {
        if (x < 0) return 0;
        String s = Long.toString(x);
        int len = s.length();
        long[][][] memo = new long[len][11][2];
        boolean[][][] seen = new boolean[len][11][2];
        return dfs(0, 10, 0, true, s, memo, seen);
    }

    static long dfs(int pos, int prev, int started, boolean tight,
                    String s, long[][][] memo, boolean[][][] seen) {
        if (pos == s.length()) return 1;
        if (!tight && seen[pos][prev][started]) return memo[pos][prev][started];
        int limit = tight ? s.charAt(pos) - '0' : 9;
        long total = 0;
        for (int d = 0; d <= limit; d++) {
            int nstarted = (started == 1 || d != 0) ? 1 : 0;
            if (nstarted == 1 && started == 1 && d == prev) continue;
            int nprev = nstarted == 1 ? d : 10;
            total += dfs(pos + 1, nprev, nstarted, tight && d == limit,
                         s, memo, seen);
        }
        if (!tight) {
            seen[pos][prev][started] = true;
            memo[pos][prev][started] = total;
        }
        return total;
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
