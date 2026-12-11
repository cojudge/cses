import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl(), m = (int) nl();
        long[] a = new long[n], b = new long[m];
        for (int i = 0; i < n; i++) a[i] = nl();
        for (int i = 0; i < m; i++) b[i] = nl();
        int[][] L = new int[n + 1][m + 1];
        for (int i = 1; i <= n; i++)
            for (int j = 1; j <= m; j++)
                L[i][j] = a[i - 1] == b[j - 1] ? L[i - 1][j - 1] + 1 : Math.max(L[i - 1][j], L[i][j - 1]);
        // walk back from the end, collecting elements in reverse
        int i = n, j = m;
        ArrayList<Long> rev = new ArrayList<>();
        while (i > 0 && j > 0) {
            if (a[i - 1] == b[j - 1]) { rev.add(a[i - 1]); i--; j--; }
            else if (L[i - 1][j] >= L[i][j - 1]) i--;
            else j--;
        }
        StringBuilder sb = new StringBuilder();
        sb.append(L[n][m]).append('\n');
        for (int k = rev.size() - 1; k >= 0; k--) {
            sb.append(rev.get(k));
            if (k > 0) sb.append(' ');
        }
        sb.append('\n');
        System.out.println(sb);
    }

    static InputStream is = System.in;
    static byte[] buf = new byte[1 << 16];
    static int len = 0, ptr = 0;

    static int rd() throws IOException {
        if (ptr == len) { len = is.read(buf, 0, buf.length); ptr = 0; if (len <= 0) return -1; }
        return buf[ptr++];
    }

    static long nl() throws IOException {
        int b = rd();
        while (b != '-' && (b < '0' || b > '9')) b = rd();
        boolean neg = false;
        if (b == '-') { neg = true; b = rd(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = rd(); }
        return neg ? -r : r;
    }

    static String word() throws IOException {
        int b = rd();
        while (b <= ' ') b = rd();
        StringBuilder sb = new StringBuilder();
        while (b > ' ') { sb.append((char) b); b = rd(); }
        return sb.toString();
    }
}
