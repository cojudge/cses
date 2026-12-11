import java.io.*;
import java.util.*;

/** Reference solution: Counting Rooms (CSES 1192). Iterative flood fill with an explicit stack. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in), m = nextInt(in);
        boolean[] floor = new boolean[n * m];
        for (int i = 0; i < n * m; i++) {
            int b = in.read();
            while (b != '.' && b != '#') b = in.read();
            floor[i] = b == '.';
        }
        int[] stack = new int[n * m];
        int rooms = 0;
        for (int s = 0; s < n * m; s++) {
            if (!floor[s]) continue;
            rooms++;
            int top = 0;
            stack[top++] = s;
            floor[s] = false;
            while (top > 0) {
                int c = stack[--top], r = c / m, col = c % m;
                if (r > 0 && floor[c - m]) { floor[c - m] = false; stack[top++] = c - m; }
                if (r < n - 1 && floor[c + m]) { floor[c + m] = false; stack[top++] = c + m; }
                if (col > 0 && floor[c - 1]) { floor[c - 1] = false; stack[top++] = c - 1; }
                if (col < m - 1 && floor[c + 1]) { floor[c + 1] = false; stack[top++] = c + 1; }
            }
        }
        System.out.println(rooms);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
