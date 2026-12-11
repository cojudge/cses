import java.io.*;

/** Reference solution: Corner Subgrid Count (CSES 2137). Row-pair bitsets. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int words = (n + 63) / 64;
        long[][] bits = new long[n][words];
        for (int i = 0; i < n; i++) {
            String row = in.nextToken();
            for (int c = 0; c < n; c++) {
                if (row.charAt(c) == '1') {
                    bits[i][c >> 6] |= 1L << (c & 63);
                }
            }
        }

        long answer = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                long common = 0;
                for (int w = 0; w < words; w++) {
                    common += Long.bitCount(bits[i][w] & bits[j][w]);
                }
                answer += common * (common - 1) / 2;
            }
        }
        System.out.print(answer + "\n");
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
