import java.io.*;
import java.util.*;

/** Reference solution: Palindrome Reorder (CSES 1755). */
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
        int[] cnt = new int[26];
        for (int i = 0; i < s.length(); i++) cnt[s.charAt(i) - 'A']++;
        int odd = -1;
        for (int c = 0; c < 26; c++) {
            if (cnt[c] % 2 != 0) {
                if (odd != -1) { System.out.println("NO SOLUTION"); return; }
                odd = c;
            }
        }
        char[] res = new char[s.length()];
        int l = 0, r = s.length() - 1;
        for (int c = 0; c < 26; c++) {
            for (int k = 0; k < cnt[c] / 2; k++) { res[l++] = (char) ('A' + c); res[r--] = (char) ('A' + c); }
        }
        if (odd != -1) res[l] = (char) ('A' + odd);
        System.out.println(new String(res));
    }
}
