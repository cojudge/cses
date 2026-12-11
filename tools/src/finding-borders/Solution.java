import java.io.*;
import java.util.*;

/** Reference solution: Finding Borders (CSES 1732). Prefix function chain. */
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

        int[] pi = new int[n];
        for (int i = 1; i < n; i++) {
            int j = pi[i - 1];
            while (j > 0 && s.charAt(i) != s.charAt(j)) j = pi[j - 1];
            if (s.charAt(i) == s.charAt(j)) j++;
            pi[i] = j;
        }

        // pi[n - 1] is the longest border; following pi links from there
        // visits every shorter border in decreasing order.
        List<Integer> borders = new ArrayList<>();
        for (int len = n == 0 ? 0 : pi[n - 1]; len > 0; len = pi[len - 1]) {
            borders.add(len);
        }
        StringBuilder sb = new StringBuilder();
        for (int i = borders.size() - 1; i >= 0; i--) {
            if (sb.length() > 0) sb.append(' ');
            sb.append(borders.get(i));
        }
        sb.append('\n');
        System.out.print(sb);
    }
}
