import java.io.*;

/** Reference solution: Common Divisors (CSES 1081). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int maxX = 0;
        int[] freq = new int[1000001];
        for (int i = 0; i < n; i++) {
            int x = nextInt(in);
            freq[x]++;
            if (x > maxX) maxX = x;
        }
        int answer = 1;
        for (int d = maxX; d >= 1; d--) {
            int cnt = 0;
            for (int m = d; m <= maxX; m += d) cnt += freq[m];
            if (cnt >= 2) { answer = d; break; }
        }
        System.out.println(answer);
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
