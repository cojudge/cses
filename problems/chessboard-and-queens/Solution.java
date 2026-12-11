import java.io.*;
import java.util.*;

/** Reference solution: Chessboard and Queens (CSES 1624). */
public class Main {

    // Fast input: tokens separated by whitespace.
    static final DataInputStream IN = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static int peek() throws IOException { return IN.read(); }
    static String next() throws IOException {
        int b = IN.read();
        while (b != -1 && b <= ' ') b = IN.read();
        StringBuilder sb = new StringBuilder();
        while (b > ' ') { sb.append((char) b); b = IN.read(); }
        return sb.toString();
    }
    static long nextLong() throws IOException {
        int b = IN.read();
        while (b != '-' && (b < '0' || b > '9')) b = IN.read();
        boolean neg = b == '-';
        if (neg) b = IN.read();
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = IN.read(); }
        return neg ? -r : r;
    }
    static int nextInt() throws IOException { return (int) nextLong(); }

    static char[][] board = new char[8][];
    static boolean[] col = new boolean[8], d1 = new boolean[15], d2 = new boolean[15];
    static int count = 0;
    static void place(int r) {
        if (r == 8) { count++; return; }
        for (int c = 0; c < 8; c++) {
            if (board[r][c] == '.' && !col[c] && !d1[r + c] && !d2[r - c + 7]) {
                col[c] = d1[r + c] = d2[r - c + 7] = true;
                place(r + 1);
                col[c] = d1[r + c] = d2[r - c + 7] = false;
            }
        }
    }
    public static void main(String[] args) throws IOException {
        for (int i = 0; i < 8; i++) board[i] = next().toCharArray();
        place(0);
        System.out.println(count);
    }
}
