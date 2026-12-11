import java.io.*;
import java.util.*;

/** Reference solution: Nearest Smaller Values (CSES 1645). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }

    public static void main(String[] args) throws IOException {
        int n = ni();
        int[] x = new int[n + 1];
        int[] stack = new int[n + 1];
        int top = 0;
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            x[i] = ni();
            while (top > 0 && x[stack[top - 1]] >= x[i]) top--;
            sb.append(top == 0 ? 0 : stack[top - 1]).append(i < n ? ' ' : '\n');
            stack[top++] = i;
        }
        System.out.print(sb);
    }
}
