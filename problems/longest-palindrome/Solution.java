import java.io.*;

/** Reference solution: Longest Palindrome (CSES 1111). Manacher, via separators. */
public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in), 1 << 16);
        String s = null;
        String line;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (!line.isEmpty()) { s = line; break; }
        }
        if (s == null) return;
        int n = s.length();

        // Insert '#' between every pair of characters so odd and even
        // palindromes both become odd palindromes in the transformed text.
        StringBuilder tb = new StringBuilder(2 * n + 1);
        tb.append('#');
        for (int i = 0; i < n; i++) {
            tb.append(s.charAt(i));
            tb.append('#');
        }
        String t = tb.toString();
        int m = t.length();
        int[] p = new int[m];  // radius in transformed coordinates
        int center = 0, right = -1;
        int bestCenter = 0, bestRadius = 0;
        for (int i = 0; i < m; i++) {
            int mirror = 2 * center - i;
            if (i < right) p[i] = Math.min(right - i, p[mirror]);
            while (i - p[i] - 1 >= 0 && i + p[i] + 1 < m
                    && t.charAt(i - p[i] - 1) == t.charAt(i + p[i] + 1)) {
                p[i]++;
            }
            if (i + p[i] > right) {
                center = i;
                right = i + p[i];
            }
            if (p[i] > bestRadius) {
                bestRadius = p[i];
                bestCenter = i;
            }
        }
        // Radius in transformed coordinates equals the original length,
        // and the original start is (center - radius) / 2.
        int start = (bestCenter - bestRadius) / 2;
        System.out.print(s.substring(start, start + bestRadius) + "\n");
    }
}
