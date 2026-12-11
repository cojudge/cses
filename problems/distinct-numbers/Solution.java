import java.io.*;
import java.util.*;

/** Reference solution: Distinct Numbers (CSES 1621). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = nextInt(in);
        Arrays.sort(a);
        int distinct = n > 0 ? 1 : 0;
        for (int i = 1; i < n; i++) if (a[i] != a[i - 1]) distinct++;
        System.out.println(distinct);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
