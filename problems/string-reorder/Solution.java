import java.io.*;
import java.util.*;

/** Reference solution: String Reorder (CSES 1743). */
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

    public static void main(String[] args) throws IOException {
        String s = next();
        int n = s.length();
        int[] cnt = new int[26];
        for (int i = 0; i < n; i++) cnt[s.charAt(i) - 'A']++;
        for (int c = 0; c < 26; c++) if (cnt[c] > (n + 1) / 2) { System.out.println(-1); return; }
        char[] res = new char[n];
        int prev = -1;
        for (int pos = 0; pos < n; pos++) {
            int remaining = n - pos - 1, chosen = -1;
            for (int c = 0; c < 26 && chosen < 0; c++) {
                if (cnt[c] == 0 || c == prev) continue;
                cnt[c]--;
                boolean ok = true;
                for (int d = 0; d < 26; d++) {
                    int lim = d == c ? remaining / 2 : (remaining + 1) / 2;
                    if (cnt[d] > lim) { ok = false; break; }
                }
                if (ok) chosen = c; else cnt[c]++;
            }
            if (chosen < 0) { System.out.println(-1); return; }
            res[pos] = (char) ('A' + chosen);
            prev = chosen;
        }
        System.out.println(new String(res));
    }
}
