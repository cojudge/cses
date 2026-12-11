import java.io.*;
import java.util.*;

/** Reference solution: Pattern Positions (CSES 2104). Suffix automaton with end-position counts and first end positions. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = readToken();
        byte[] s = Arrays.copyOf(buf, n);
        int cap = 2 * n + 2;
        int[][] next = new int[26][cap];
        for (int[] row : next) Arrays.fill(row, -1);
        int[] link = new int[cap], length = new int[cap], firstEnd = new int[cap];
        long[] cnt = new long[cap];
        int sz = 1, last = 0;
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
                    link[clone] = link[q]; firstEnd[clone] = firstEnd[q]; cnt[clone] = 0;
                    while (p != -1 && next[c][p] == q) { next[c][p] = clone; p = link[p]; }
                    link[q] = link[cur] = clone;
                }
            }
            last = cur;
        }
        // propagate end-position counts along suffix links, longest states first (counting sort by length)
        int[] bucket = new int[n + 2], order = new int[sz];
        for (int v = 0; v < sz; v++) bucket[length[v]]++;
        for (int i = 1; i <= n; i++) bucket[i] += bucket[i - 1];
        for (int v = sz - 1; v >= 0; v--) order[--bucket[length[v]]] = v;
        for (int i = sz - 1; i > 0; i--) { int v = order[i]; cnt[link[v]] += cnt[v]; }
        int k = nextInt();
        StringBuilder sb = new StringBuilder();
        for (int t = 0; t < k; t++) {
            int len = readToken(), st = 0;
            for (int j = 0; j < len && st >= 0; j++) st = next[buf[j] - 'a'][st];
            sb.append(st >= 0 ? firstEnd[st] - len + 2 : -1).append('\n');
        }
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static byte[] buf = new byte[1 << 20];

    static int readToken() throws IOException { // reads the next token into buf, returns its length
        int b = in.read();
        while (b == ' ' || b == '\n' || b == '\r') b = in.read();
        int len = 0;
        while (b > ' ') { if (len == buf.length) buf = Arrays.copyOf(buf, len * 2); buf[len++] = (byte) b; b = in.read(); }
        return len;
    }

    static int nextInt() throws IOException { int len = readToken(), r = 0; for (int i = 0; i < len; i++) r = r * 10 + (buf[i] - '0'); return r; }
}
