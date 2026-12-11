import java.io.*;

/** Reference solution: All Palindromes (CSES 3138). */
public class Main {
    public static void main(String[] args) throws IOException {
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) s = s.split("\\s+")[0];
        int n = s.length();
        if (n == 0) return;

        // Manacher radii: d1[c] = number of odd palindromes centred at c,
        // d2[c] = number of even palindromes centred between c-1 and c.
        int[] d1 = new int[n];
        int left = 0, right = -1;
        for (int c = 0; c < n; c++) {
            int k = (c > right) ? 1 : Math.min(d1[left + right - c], right - c + 1);
            while (c - k >= 0 && c + k < n && s.charAt(c - k) == s.charAt(c + k)) k++;
            d1[c] = k;
            k--;
            if (c + k > right) {
                left = c - k;
                right = c + k;
            }
        }
        int[] d2 = new int[n];
        left = 0;
        right = -1;
        for (int c = 0; c < n; c++) {
            int k = (c > right) ? 0 : Math.min(d2[left + right - c + 1], right - c + 1);
            while (c - k - 1 >= 0 && c + k < n && s.charAt(c - k - 1) == s.charAt(c + k)) k++;
            d2[c] = k;
            k--;
            if (c + k > right) {
                left = c - k - 1;
                right = c + k;
            }
        }

        // Sweep the right end r: the earliest centre whose palindrome
        // still reaches r gives the longest palindrome ending at r.
        StringBuilder out = new StringBuilder();
        int oddLo = 0, evenLo = 0;
        for (int r = 0; r < n; r++) {
            while (oddLo <= r && oddLo + d1[oddLo] - 1 < r) oddLo++;
            int best = 2 * (r - oddLo) + 1;
            while (evenLo <= r && evenLo + d2[evenLo] - 1 < r) evenLo++;
            if (evenLo <= r) best = Math.max(best, 2 * (r - evenLo + 1));
            if (r > 0) out.append(' ');
            out.append(best);
        }
        System.out.println(out);
    }
}
