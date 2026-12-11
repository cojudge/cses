import java.io.*;

/** Reference solution: Finding Periods (CSES 1733). */
public class Main {
    public static void main(String[] args) throws IOException {
        String s = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!s.isEmpty()) {
            s = s.split("\\s+")[0];
        }
        int n = s.length();
        if (n == 0) return;

        // pi[i] = length of the longest proper border of s[0..i].
        int[] pi = new int[n];
        for (int i = 1; i < n; i++) {
            int j = pi[i - 1];
            while (j > 0 && s.charAt(i) != s.charAt(j)) j = pi[j - 1];
            if (s.charAt(i) == s.charAt(j)) j++;
            pi[i] = j;
        }

        // Following pi links visits border lengths from large to small,
        // so the periods n - border come out in increasing order, with
        // border 0 (period n) appended last.
        StringBuilder out = new StringBuilder();
        int length = pi[n - 1];
        java.util.ArrayList<Integer> periods = new java.util.ArrayList<>();
        while (length > 0) {
            periods.add(n - length);
            length = pi[length - 1];
        }
        periods.add(n);
        for (int i = 0; i < periods.size(); i++) {
            if (i > 0) out.append(' ');
            out.append(periods.get(i));
        }
        System.out.println(out);
    }
}
