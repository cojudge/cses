import java.io.*;
import java.util.*;

/** Reference solution: Corner Subgrid Check (CSES 3360). Column-pair bitsets. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int k = in.nextInt();
        String[] grid = new String[n];
        for (int i = 0; i < n; i++) grid[i] = in.nextToken();

        int words = (n + 63) / 64;
        StringBuilder sb = new StringBuilder();
        int[] pos = new int[n];
        for (int letter = 0; letter < k; letter++) {
            char ch = (char) ('A' + letter);
            // seen[c * words + w]: bit c2 set means an earlier row had
            // this letter in both columns c and c2.
            long[] seen = new long[n * words];
            long[] mask = new long[words];
            boolean found = false;
            for (int r = 0; r < n && !found; r++) {
                Arrays.fill(mask, 0);
                int pc = 0;
                String row = grid[r];
                for (int c = 0; c < n; c++) {
                    if (row.charAt(c) == ch) {
                        pos[pc++] = c;
                        mask[c >> 6] |= 1L << (c & 63);
                    }
                }
                // Does this row repeat a column pair from an earlier row?
                for (int t = 0; t < pc && !found; t++) {
                    int c = pos[t];
                    int startWord = c >> 6;
                    for (int w = startWord; w < words; w++) {
                        if ((seen[c * words + w] & masked(mask[w], w, c, startWord)) != 0) {
                            found = true;
                            break;
                        }
                    }
                }
                if (found) break;
                // Record this row's column pairs for later rows.
                for (int t = 0; t < pc; t++) {
                    int c = pos[t];
                    int startWord = c >> 6;
                    for (int w = startWord; w < words; w++) {
                        seen[c * words + w] |= masked(mask[w], w, c, startWord);
                    }
                }
            }
            sb.append(found ? "YES\n" : "NO\n");
        }
        System.out.print(sb);
    }

    // Bits of `word` at columns strictly greater than c.
    static long masked(long word, int w, int c, int startWord) {
        if (w != startWord) return word;
        int off = c & 63;
        return off == 63 ? 0L : word & (~0L << (off + 1));
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        String nextToken() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && c <= ' ');
            if (c == -1) return "";
            StringBuilder sb = new StringBuilder();
            while (c != -1 && c > ' ') {
                sb.append((char) c);
                c = in.read();
            }
            return sb.toString();
        }

        int nextInt() throws IOException {
            return Integer.parseInt(nextToken());
        }
    }
}
