import java.io.*;

/** Reference solution: Monotone Subsequences (CSES 2215). Increasing blocks of size k in decreasing block order. */
public class Main {
    public static void main(String[] args) throws IOException {
        int t = nextInt();
        StringBuilder sb = new StringBuilder();
        while (t-- > 0) {
            int n = nextInt(), k = nextInt();
            if ((long) k * k < n) { sb.append("IMPOSSIBLE\n"); continue; }
            // blocks of values [hi-k+1 .. hi], starting with the largest values
            boolean first = true;
            for (int hi = n; hi >= 1; hi -= k) {
                int lo = Math.max(1, hi - k + 1);
                for (int v = lo; v <= hi; v++) { if (!first) sb.append(' '); sb.append(v); first = false; }
            }
            sb.append('\n');
        }
        System.out.print(sb);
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
