import java.io.*;
import java.util.*;

/** Reference solution: Moving Robots (CSES 1726). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int k = nextInt(in);

        // Neighbour lists for the 64 squares, indexed by x * 8 + y.
        List<List<Integer>> neighbours = new ArrayList<>();
        for (int x = 0; x < 8; x++) {
            for (int y = 0; y < 8; y++) {
                List<Integer> nb = new ArrayList<>();
                if (x > 0) nb.add((x - 1) * 8 + y);
                if (x < 7) nb.add((x + 1) * 8 + y);
                if (y > 0) nb.add(x * 8 + (y - 1));
                if (y < 7) nb.add(x * 8 + (y + 1));
                neighbours.add(nb);
            }
        }

        // arrive[start][target]: probability that a robot starting at
        // `start` is on `target` after k steps.
        double[][] arrive = new double[64][64];
        for (int start = 0; start < 64; start++) {
            double[] cur = new double[64];
            cur[start] = 1.0;
            for (int step = 0; step < k; step++) {
                double[] nxt = new double[64];
                for (int cell = 0; cell < 64; cell++) {
                    if (cur[cell] == 0.0) continue;
                    List<Integer> nb = neighbours.get(cell);
                    double share = cur[cell] / nb.size();
                    for (int nbCell : nb) nxt[nbCell] += share;
                }
                cur = nxt;
            }
            arrive[start] = cur;
        }

        double expected = 0.0;
        for (int target = 0; target < 64; target++) {
            double emptyProb = 1.0;
            for (int start = 0; start < 64; start++) {
                emptyProb *= 1.0 - arrive[start][target];
            }
            expected += emptyProb;
        }
        System.out.printf(Locale.US, "%.6f%n", expected);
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
