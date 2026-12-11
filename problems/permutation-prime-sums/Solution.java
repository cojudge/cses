import java.io.*;

/** Reference solution: Permutation Prime Sums (CSES 3423). a = identity, b pairs i with p - i for a prime p. */
public class Main {
    public static void main(String[] args) throws IOException {
        int n = nextInt();
        boolean[] composite = new boolean[2 * n + 2];
        for (int i = 2; (long) i * i <= 2 * n + 1; i++)
            if (!composite[i]) for (int j = i * i; j <= 2 * n + 1; j += i) composite[j] = true;
        int[] b = new int[n + 1];
        int top = n;
        while (top > 0) {
            int p = top + 1;
            while (composite[p]) p++;       // smallest prime > top; p <= 2*top by Bertrand
            for (int i = p - top; i <= top; i++) b[i] = p - i;
            top = p - top - 1;
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= n; i++) { if (i > 1) sb.append(' '); sb.append(i); }
        sb.append('\n');
        for (int i = 1; i <= n; i++) { if (i > 1) sb.append(' '); sb.append(b[i]); }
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
