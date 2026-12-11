import java.io.*;

/** Reference solution: Required Substring (CSES 1112). KMP-automaton DP. */
public class Main {
    static final long MOD = 1_000_000_007L;

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in), 1 << 16);
        String first = nextLine(br);
        String pattern = nextLine(br);
        if (first == null || pattern == null) return;
        int n = Integer.parseInt(first.trim());
        int m = pattern.length();

        int[] pi = new int[m];
        for (int i = 1; i < m; i++) {
            int j = pi[i - 1];
            while (j > 0 && pattern.charAt(i) != pattern.charAt(j)) j = pi[j - 1];
            if (pattern.charAt(i) == pattern.charAt(j)) j++;
            pi[i] = j;
        }

        // go[state][c] = new matched-prefix length after appending letter c
        // in automaton state `state` (the result m means "pattern found").
        int[][] go = new int[m][26];
        for (int state = 0; state < m; state++) {
            for (int c = 0; c < 26; c++) {
                char ch = (char) ('A' + c);
                int j = state;
                while (j > 0 && pattern.charAt(j) != ch) j = pi[j - 1];
                if (pattern.charAt(j) == ch) j++;
                go[state][c] = j;
            }
        }

        // dp[state] = number of built strings whose longest pattern-prefix
        // suffix has length `state` and which avoid the pattern so far.
        long[] dp = new long[m];
        dp[0] = 1;
        for (int len = 0; len < n; len++) {
            long[] ndp = new long[m];
            for (int state = 0; state < m; state++) {
                if (dp[state] == 0) continue;
                for (int c = 0; c < 26; c++) {
                    int ns = go[state][c];
                    if (ns < m) {
                        ndp[ns] = (ndp[ns] + dp[state]) % MOD;
                    }
                }
            }
            dp = ndp;
        }
        long avoid = 0;
        for (long v : dp) avoid = (avoid + v) % MOD;

        long total = 1;
        for (int i = 0; i < n; i++) total = total * 26 % MOD;

        long answer = (total - avoid) % MOD;
        if (answer < 0) answer += MOD;
        System.out.print(answer + "\n");
    }

    static String nextLine(BufferedReader br) throws IOException {
        String line;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (!line.isEmpty()) return line;
        }
        return null;
    }
}
