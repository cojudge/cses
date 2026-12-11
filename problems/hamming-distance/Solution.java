import java.io.*;
import java.util.*;

/** Reference solution: Hamming Distance (CSES 2136). Bit encoding + popcount. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int k = in.nextInt();
        int[] code = new int[n];
        for (int i = 0; i < n; i++) {
            String s = in.nextToken();
            int v = 0;
            for (int j = 0; j < k; j++) {
                if (s.charAt(j) == '1') v |= 1 << j;
            }
            code[i] = v;
        }

        // Distance 0: a duplicate string.
        int[] sorted = code.clone();
        Arrays.sort(sorted);
        for (int i = 1; i < n; i++) {
            if (sorted[i] == sorted[i - 1]) {
                System.out.print("0\n");
                return;
            }
        }

        // Distance 1: flip each bit in turn and look the variant up.
        Set<Integer> present = new HashSet<>();
        for (int v : code) present.add(v);
        for (int v : code) {
            for (int b = 0; b < k; b++) {
                if (present.contains(v ^ (1 << b))) {
                    System.out.print("1\n");
                    return;
                }
            }
        }

        // Distances 0 and 1 are excluded, so a pair at distance 2 is
        // optimal and can stop the search immediately.
        int best = k;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                int d = Integer.bitCount(code[i] ^ code[j]);
                if (d == 2) {
                    System.out.print("2\n");
                    return;
                }
                if (d < best) best = d;
            }
        }
        System.out.print(best + "\n");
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
