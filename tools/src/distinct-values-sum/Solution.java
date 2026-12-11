import java.io.*;
import java.util.HashMap;
import java.util.Map;

/** Reference solution: Distinct Values Sum (CSES 3150). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);

        // Answer = sum over distinct values v of (#subarrays containing
        // v) = (#distinct) * (#subarrays) - sum over v of the subarrays
        // avoiding v, where the latter splits into gaps between
        // consecutive occurrences of v.
        Map<Integer, Integer> lastPos = new HashMap<>();
        long avoiding = 0;
        for (int i = 0; i < n; i++) {
            int x = nextInt(in);
            Integer prev = lastPos.get(x);
            long gap = (prev != null) ? (i - prev - 1L) : i;
            avoiding += gap * (gap + 1) / 2;
            lastPos.put(x, i);
        }
        for (int pos : lastPos.values()) {
            long gap = n - 1L - pos;
            avoiding += gap * (gap + 1) / 2;
        }
        long totalSubarrays = (long) n * (n + 1) / 2;
        long answer = (long) lastPos.size() * totalSubarrays - avoiding;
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
