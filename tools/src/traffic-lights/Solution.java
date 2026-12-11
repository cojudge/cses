import java.io.*;
import java.util.*;

/** Reference solution: Traffic Lights (CSES 1163). */
public class Main {
    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    static long nl() throws IOException {
        int b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = false;
        if (b == '-') { neg = true; b = in.read(); }
        long r = 0;
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
    static int ni() throws IOException { return (int) nl(); }

    public static void main(String[] args) throws IOException {
        int x = ni(), n = ni();
        int[] p = new int[n];
        for (int i = 0; i < n; i++) p[i] = ni();
        TreeSet<Integer> lights = new TreeSet<>();
        TreeMap<Integer, Integer> gaps = new TreeMap<>();   // gap length -> count
        lights.add(0);
        lights.add(x);
        gaps.put(x, 1);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            int lo = lights.lower(p[i]), hi = lights.higher(p[i]);
            int g = hi - lo;
            if (gaps.merge(g, -1, Integer::sum) == 0) gaps.remove(g);
            gaps.merge(p[i] - lo, 1, Integer::sum);
            gaps.merge(hi - p[i], 1, Integer::sum);
            lights.add(p[i]);
            if (i > 0) sb.append(' ');
            sb.append(gaps.lastKey());
        }
        System.out.println(sb);
    }
}
