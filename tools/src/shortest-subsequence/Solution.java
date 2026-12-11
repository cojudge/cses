import java.io.*;

/** Reference solution: Shortest Subsequence (CSES 1087). */
public class Main {
    public static void main(String[] args) throws IOException {
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) s = s.split("\\s+")[0];

        // Greedy rounds: scan until all four letters have appeared.
        // The letter completing a round is the farthest-reaching first
        // occurrence, so appending it makes the remaining suffix as
        // short as possible. In the final partial round, append a
        // letter that never appeared.
        String letters = "ACGT";
        StringBuilder answer = new StringBuilder();
        boolean[] seen = new boolean[4];
        int seenCount = 0;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            int c = letters.indexOf(ch);
            if (c < 0) continue;
            if (!seen[c]) {
                seen[c] = true;
                seenCount++;
                if (seenCount == 4) {
                    answer.append(ch);
                    seen = new boolean[4];
                    seenCount = 0;
                }
            }
        }
        for (int c = 0; c < 4; c++) {
            if (!seen[c]) {
                answer.append(letters.charAt(c));
                break;
            }
        }
        System.out.println(answer);
    }
}
