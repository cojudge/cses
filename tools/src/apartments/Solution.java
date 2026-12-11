import java.io.*;
import java.util.*;

/** Reference solution: Apartments (CSES 1084). */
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
        int n = ni(), m = ni();
        long k = nl();
        int[] a = new int[n], b = new int[m];
        for (int i = 0; i < n; i++) a[i] = ni();
        for (int i = 0; i < m; i++) b[i] = ni();
        Arrays.sort(a);
        Arrays.sort(b);
        int i = 0, j = 0, cnt = 0;
        while (i < n && j < m) {
            if (b[j] < a[i] - k) j++;
            else if (b[j] > a[i] + k) i++;
            else { cnt++; i++; j++; }
        }
        System.out.println(cnt);
    }
}
