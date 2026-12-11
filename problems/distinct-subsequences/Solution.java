import java.io.*;

/** Reference solution: Distinct Subsequences (CSES 1149). */
public class Main {
    static final long MOD = 1000000007L;

    public static void main(String[] args) throws IOException {
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) s = s.split("\\s+")[0];

        // dp = number of distinct subsequences of the processed prefix,
        // including the empty subsequence. Appending character c creates
        // the old subsequences with c appended; those already created at
        // the previous occurrence of c are counted in last[c] (the dp
        // value just before that occurrence) and must be subtracted.
        long dp = 1;
        long[] last = new long[26];
        for (int i = 0; i < s.length(); i++) {
            int c = s.charAt(i) - 'a';
            long next = (2 * dp - last[c]) % MOD;
            if (next < 0) next += MOD;
            last[c] = dp;
            dp = next;
        }
        long answer = dp - 1;
        if (answer < 0) answer += MOD;
        System.out.println(answer);
    }
}
