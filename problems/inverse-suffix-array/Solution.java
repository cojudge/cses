import java.io.*;
import java.util.*;

/** Reference solution: Inverse Suffix Array (CSES 3225). Greedy letters along the suffix array. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nextLong();
        int[] sa = new int[n], rank = new int[n + 1];
        for (int i = 0; i < n; i++) sa[i] = (int) nextLong() - 1;
        for (int i = 0; i < n; i++) rank[sa[i]] = i;
        rank[n] = -1; // the empty suffix is smaller than everything
        char[] s = new char[n];
        int letter = 0;
        s[sa[0]] = 'a';
        for (int i = 1; i < n; i++) {
            if (rank[sa[i - 1] + 1] > rank[sa[i] + 1]) letter++; // same first letter would put them in the wrong order
            if (letter >= 26) { System.out.println(-1); return; }
            s[sa[i]] = (char) ('a' + letter);
        }
        System.out.println(new String(s));
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static byte[] buf = new byte[1 << 20];

    static int readToken() throws IOException { // next token into buf, returns its length
        int b = in.read();
        while (b == ' ' || b == '\n' || b == '\r') b = in.read();
        int len = 0;
        while (b > ' ') { if (len == buf.length) buf = Arrays.copyOf(buf, len * 2); buf[len++] = (byte) b; b = in.read(); }
        return len;
    }

    static long nextLong() throws IOException { int len = readToken(); long r = 0; for (int i = 0; i < len; i++) r = r * 10 + (buf[i] - '0'); return r; }
}
