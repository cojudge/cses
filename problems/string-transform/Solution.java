import java.io.*;

/** Reference solution: String Transform (CSES 1113), inverse Burrows-Wheeler. */
public class Main {
    public static void main(String[] args) throws IOException {
        String t = new String(System.in.readAllBytes(), java.nio.charset.StandardCharsets.UTF_8).trim();
        if (!t.isEmpty()) t = t.split("\\s+")[0];
        int n = t.length();
        if (n <= 1) {
            System.out.println();
            return;
        }

        // Codes: '#' -> 0, 'a'..'z' -> 1..26 (the sorted character order).
        int[] code = new int[n];
        int[] counts = new int[27];
        int hashRow = -1;
        for (int i = 0; i < n; i++) {
            char ch = t.charAt(i);
            code[i] = (ch == '#') ? 0 : ch - 'a' + 1;
            counts[code[i]]++;
            if (ch == '#') hashRow = i;
        }

        // trans[i] = first-column position of the occurrence of t[i]
        // coming from row i; invert this LF permutation.
        int[] occ = new int[27];
        int running = 0;
        for (int c = 0; c < 27; c++) {
            occ[c] = running;
            running += counts[c];
        }
        int[] invTrans = new int[n];
        for (int i = 0; i < n; i++) {
            int p = occ[code[i]]++;
            invTrans[p] = i;
        }

        // Follow the inverse LF-mapping from the row ending in '#';
        // the first n-1 emitted characters are the original string.
        StringBuilder out = new StringBuilder(n - 1);
        int row = hashRow;
        for (int i = 0; i < n - 1; i++) {
            row = invTrans[row];
            int c = code[row];
            out.append(c == 0 ? '#' : (char) ('a' + c - 1));
        }
        System.out.println(out);
    }
}
