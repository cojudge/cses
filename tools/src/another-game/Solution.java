import java.io.*;

/** Reference solution: Another Game (CSES 2208). Losing iff every heap is even. */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder sb = new StringBuilder();
        for (int tc = 0; tc < t; tc++) {
            int n = nextInt(in);
            boolean anyOdd = false;
            for (int i = 0; i < n; i++) {
                if ((nextInt(in) & 1) != 0) anyOdd = true;
            }
            sb.append(anyOdd ? "first\n" : "second\n");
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
