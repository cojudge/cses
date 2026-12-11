import java.io.*;
import java.util.*;

/** Reference solution: Collecting Numbers (CSES 2216). */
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
        int[] pos = new int[n + 2];
        for (int i = 0; i < n; i++) pos[ni()] = i;
        int rounds = 1;
        for (int v = 1; v < n; v++) if (pos[v + 1] < pos[v]) rounds++;
        System.out.println(rounds);
    }
}
