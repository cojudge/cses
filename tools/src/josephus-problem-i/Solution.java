import java.io.*;
import java.util.*;

/** Reference solution: Josephus Problem I (CSES 2162). */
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
        int[] q = new int[2 * n + 2];            // array-backed queue
        int head = 0, tail = 0;
        for (int i = 1; i <= n; i++) q[tail++] = i;
        StringBuilder sb = new StringBuilder();
        int removed = 0;
        while (head < tail) {
            q[tail++ % q.length] = q[head++ % q.length];   // skipped child goes to the back
            if (head < tail) {
                sb.append(q[head++ % q.length]);
                if (++removed < n) sb.append(' ');
            }
        }
        System.out.println(sb);
    }
}
