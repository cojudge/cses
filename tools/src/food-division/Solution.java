import java.io.*;
import java.util.Arrays;

/** Reference solution: Food Division (CSES 1189). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        long[] aVals = new long[n];
        for (int i = 0; i < n; i++) aVals[i] = nextLong(in);
        long[] pref = new long[n];
        long running = 0;
        for (int i = 0; i < n; i++) {
            running += aVals[i] - nextLong(in);
            pref[i] = running;
        }
        // pref[i] is the prefix surplus through child i. With C the net
        // flow across the last edge, the flow across edge i is
        // C + pref[i]; the total number of steps sum |C + pref[i]| is
        // minimised by C = -median(pref).
        long[] sorted = pref.clone();
        Arrays.sort(sorted);
        long median = sorted[n / 2];
        long answer = 0;
        for (long p : pref) answer += Math.abs(p - median);
        System.out.println(answer);
    }

    static long nextLong(DataInputStream in) throws IOException {
        long r = 0;
        int b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }

    static int nextInt(DataInputStream in) throws IOException {
        return (int) nextLong(in);
    }
}
