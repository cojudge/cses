import java.io.*;
import java.util.*;

/** Reference solution: Repeating Substring (CSES 2106). Suffix automaton: longest state with at least 2 end positions. */
public class Main {
    // suffix automaton of s: transitions next[c][v], suffix links, lengths, first end position, endpos counts
    static int[][] next;
    static int[] link, length, firstEnd, order;
    static long[] cnt;
    static int sz;

    static void build(byte[] s, int n) {
        int cap = 2 * n + 2;
        next = new int[26][cap];
        for (int[] row : next) Arrays.fill(row, -1);
        link = new int[cap]; length = new int[cap]; firstEnd = new int[cap]; cnt = new long[cap];
        sz = 1;
        int last = 0;
        link[0] = -1;
        for (int i = 0; i < n; i++) {
            int c = s[i] - 'a', cur = sz++;
            length[cur] = length[last] + 1; firstEnd[cur] = i; cnt[cur] = 1;
            int p = last;
            while (p != -1 && next[c][p] == -1) { next[c][p] = cur; p = link[p]; }
            if (p == -1) link[cur] = 0;
            else {
                int q = next[c][p];
                if (length[p] + 1 == length[q]) link[cur] = q;
                else {
                    int clone = sz++;
                    length[clone] = length[p] + 1;
                    for (int a = 0; a < 26; a++) next[a][clone] = next[a][q];
                    link[clone] = link[q]; firstEnd[clone] = firstEnd[q];
                    while (p != -1 && next[c][p] == q) { next[c][p] = clone; p = link[p]; }
                    link[q] = link[cur] = clone;
                }
            }
            last = cur;
        }
        // states sorted by length (counting sort); propagate endpos counts from long to short
        int[] bucket = new int[n + 2];
        order = new int[sz];
        for (int v = 0; v < sz; v++) bucket[length[v]]++;
        for (int i = 1; i <= n; i++) bucket[i] += bucket[i - 1];
        for (int v = sz - 1; v >= 0; v--) order[--bucket[length[v]]] = v;
        for (int i = sz - 1; i > 0; i--) { int v = order[i]; cnt[link[v]] += cnt[v]; }
    }

    public static void main(String[] args) throws IOException {
        int n = readToken();
        byte[] s = Arrays.copyOf(buf, n);
        build(s, n);
        int best = 0;
        for (int v = 1; v < sz; v++) if (cnt[v] >= 2 && length[v] > length[best]) best = v;
        if (best == 0) { System.out.println(-1); return; }
        int end = firstEnd[best], len = length[best];
        System.out.println(new String(s, end - len + 1, len));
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
