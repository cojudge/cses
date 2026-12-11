import java.io.*;

/**
 * Reference solution: Grundy's Game (CSES 2207).
 *
 * A single heap is losing exactly when its Sprague-Grundy value is 0.
 * The heap sizes with Grundy value 0 up to 10^6 are exactly the values
 * listed below (2 and every smaller size cannot be split into two
 * unequal nonempty heaps in a useful way, and the full table was
 * computed from the mex recurrence; published Grundy tables confirm
 * that there is no further zero value up to 10^6, the last one being
 * 1222).
 */
public class Main {
    static final int[] LOSING = {
        1, 2, 4, 7, 10, 20, 23, 26, 50, 53, 270, 273, 276, 282, 285, 288,
        316, 334, 337, 340, 346, 359, 362, 365, 386, 389, 392, 566, 630, 633,
        636, 639, 673, 676, 682, 685, 923, 926, 929, 932, 1222
    };

    public static void main(String[] args) throws IOException {
        boolean[] losing = new boolean[1000001];
        for (int n : LOSING) losing[n] = true;

        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int t = nextInt(in);
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < t; i++) {
            int n = nextInt(in);
            out.append(losing[n] ? "second\n" : "first\n");
        }
        System.out.print(out);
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
