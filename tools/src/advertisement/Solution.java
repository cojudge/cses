import java.io.*;

/** Reference solution: Advertisement (CSES 1142). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] h = new int[n + 1];
        for (int i = 0; i < n; i++) h[i] = nextInt(in);
        h[n] = 0;

        long best = 0;
        int[] stack = new int[n + 1];
        int top = 0;
        for (int i = 0; i <= n; i++) {
            while (top > 0 && h[stack[top - 1]] > h[i]) {
                int height = h[stack[--top]];
                int left = (top > 0) ? stack[top - 1] : -1;
                long area = (long) height * (i - left - 1);
                if (area > best) best = area;
            }
            stack[top++] = i;
        }
        System.out.println(best);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
