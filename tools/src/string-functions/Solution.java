import java.io.*;
import java.util.*;

/** Reference solution: String Functions (CSES 2107). Z-algorithm and prefix function. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = readToken();
        byte[] s = buf;
        int[] z = new int[n], pi = new int[n];
        for (int i = 1, l = 0, r = 0; i < n; i++) {
            if (i < r) z[i] = Math.min(r - i, z[i - l]);
            while (i + z[i] < n && s[z[i]] == s[i + z[i]]) z[i]++;
            if (i + z[i] > r) { l = i; r = i + z[i]; }
        }
        for (int i = 1; i < n; i++) {
            int j = pi[i - 1];
            while (j > 0 && s[i] != s[j]) j = pi[j - 1];
            if (s[i] == s[j]) j++;
            pi[i] = j;
        }
        StringBuilder sb = new StringBuilder(14 * n);
        for (int i = 0; i < n; i++) sb.append(z[i]).append(i == n - 1 ? '\n' : ' ');
        for (int i = 0; i < n; i++) sb.append(pi[i]).append(i == n - 1 ? '\n' : ' ');
        PrintWriter pw = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out), 1 << 16));
        pw.print(sb);
        pw.flush();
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
