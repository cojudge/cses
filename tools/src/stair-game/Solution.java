import java.io.*;

/** Reference solution: Stair Game (CSES 1099). XOR of even stairs. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder sb = new StringBuilder();
        for (int tc = 0; tc < t; tc++) {
            int n = nextInt(in);
            int xorsum = 0;
            for (int i = 0; i < n; i++) {
                int p = nextInt(in);
                // i is 0-based; even-numbered stairs (2, 4, ...) are odd i.
                if ((i & 1) != 0) xorsum ^= p;
            }
            sb.append(xorsum != 0 ? "first" : "second").append('\n');
        }
        System.out.print(sb);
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
