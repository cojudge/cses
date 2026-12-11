import java.io.*;
import java.util.*;

/**
 * Reference solution: Word Combinations (CSES 1731).
 * DP over prefixes; words are matched by double polynomial hashes grouped by length.
 */
public class Main {
    static final long M1 = 1_000_000_007L, M2 = 998_244_353L, B = 131;

    public static void main(String[] args) throws IOException {
        int n = readToken();
        byte[] s = Arrays.copyOf(buf, n);
        int k = nextInt();
        HashMap<Integer, HashSet<Long>> byLen = new HashMap<>();
        for (int i = 0; i < k; i++) {
            int len = readToken();
            if (len > n) continue;
            long h1 = 0, h2 = 0;
            for (int j = 0; j < len; j++) { h1 = (h1 * B + buf[j]) % M1; h2 = (h2 * B + buf[j]) % M2; }
            byLen.computeIfAbsent(len, z -> new HashSet<>()).add(h1 * M2 + h2);
        }
        int[] lens = new int[byLen.size()];
        int c = 0;
        for (int L : byLen.keySet()) lens[c++] = L;
        Arrays.sort(lens);
        long[] p1 = new long[n + 1], p2 = new long[n + 1], pw1 = new long[n + 1], pw2 = new long[n + 1];
        pw1[0] = pw2[0] = 1;
        for (int i = 0; i < n; i++) {
            p1[i + 1] = (p1[i] * B + s[i]) % M1; p2[i + 1] = (p2[i] * B + s[i]) % M2;
            pw1[i + 1] = pw1[i] * B % M1; pw2[i + 1] = pw2[i] * B % M2;
        }
        long[] ways = new long[n + 1];
        ways[0] = 1;
        for (int i = 0; i < n; i++) {
            if (ways[i] == 0) continue;
            for (int L : lens) {
                if (i + L > n) break;
                long h1 = ((p1[i + L] - p1[i] * pw1[L]) % M1 + M1) % M1;
                long h2 = ((p2[i + L] - p2[i] * pw2[L]) % M2 + M2) % M2;
                if (byLen.get(L).contains(h1 * M2 + h2)) ways[i + L] = (ways[i + L] + ways[i]) % M1;
            }
        }
        System.out.println(ways[n]);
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
