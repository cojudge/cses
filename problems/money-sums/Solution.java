import java.io.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws IOException {
        int n = (int) nl();
        int[] x = new int[n];
        int total = 0;
        for (int i = 0; i < n; i++) { x[i] = (int) nl(); total += x[i]; }
        boolean[] can = new boolean[total + 1];
        can[0] = true;
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur += x[i];
            for (int s = cur; s >= x[i]; s--) if (can[s - x[i]]) can[s] = true;
        }
        StringBuilder sb = new StringBuilder();
        int cnt = 0;
        for (int s = 1; s <= total; s++) if (can[s]) cnt++;
        sb.append(cnt).append('\n');
        boolean first = true;
        for (int s = 1; s <= total; s++) {
            if (!can[s]) continue;
            if (!first) sb.append(' ');
            sb.append(s);
            first = false;
        }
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
