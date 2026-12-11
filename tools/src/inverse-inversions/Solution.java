import java.io.*;

/** Reference solution: Inverse Inversions (CSES 2214). Greedy: largest remaining first while k allows. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        long k = nextLong();
        int low = 1, high = n;
        StringBuilder sb = new StringBuilder(8 * n);
        for (int pos = 0; pos < n; pos++) {
            long remaining = high - low + 1;
            int v;
            if (k >= remaining - 1) { v = high--; k -= remaining - 1; }
            else v = low++;
            if (pos > 0) sb.append(' ');
            sb.append(v);
        }
        sb.append('\n');
        PrintWriter out = new PrintWriter(new BufferedWriter(new OutputStreamWriter(System.out)));
        out.print(sb);
        out.flush();
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static long nextLong() throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt() throws IOException { return (int) nextLong(); }
}
