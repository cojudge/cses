import java.io.*;
import java.util.*;

/** Reference solution: Replace with Difference (CSES 3159). Subset sum + signed piles. */
public class Main {
    static final class Pile {
        long signedVal;
        long unsignedVal;

        Pile(long signedVal, long unsignedVal) {
            this.signedVal = signedVal;
            this.unsignedVal = unsignedVal;
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int[] x = new int[n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            x[i] = in.nextInt();
            total += x[i];
        }
        if (total % 2 != 0) {
            System.out.print("-1\n");
            return;
        }
        int half = (int) (total / 2);

        int[] parentSum = new int[half + 1];
        int[] parentIdx = new int[half + 1];
        Arrays.fill(parentSum, -2);
        parentSum[0] = -1;
        for (int i = 0; i < n; i++) {
            for (int s = half - x[i]; s >= 0; s--) {
                if (parentSum[s] != -2 && parentSum[s + x[i]] == -2) {
                    parentSum[s + x[i]] = s;
                    parentIdx[s + x[i]] = i;
                }
            }
        }
        if (parentSum[half] == -2) {
            System.out.print("-1\n");
            return;
        }
        int[] sign = new int[n];
        Arrays.fill(sign, -1);
        for (int s = half; s > 0; ) {
            int i = parentIdx[s];
            sign[i] = 1;
            s = parentSum[s];
        }

        ArrayList<Pile> piles = new ArrayList<>();
        for (int i = 0; i < n; i++) piles.add(new Pile((long) sign[i] * x[i], x[i]));

        StringBuilder sb = new StringBuilder();
        while (piles.size() > 1) {
            int bi = -1, bj = -1;
            long bestKey1 = 0, bestKey2 = 0;
            boolean haveBest = false;
            for (int i = 0; i < piles.size(); i++) {
                for (int j = i + 1; j < piles.size(); j++) {
                    long si = piles.get(i).signedVal;
                    long sj = piles.get(j).signedVal;
                    long ns = si * sj < 0 ? si + sj
                            : (Math.abs(si) >= Math.abs(sj) ? si - sj : sj - si);
                    long k1 = si * sj < 0 ? 0 : 1;
                    long k2 = -Math.abs(ns);
                    if (!haveBest || k1 < bestKey1 || (k1 == bestKey1 && k2 < bestKey2)) {
                        haveBest = true;
                        bestKey1 = k1;
                        bestKey2 = k2;
                        bi = i;
                        bj = j;
                    }
                }
            }
            Pile pi = piles.get(bi);
            Pile pj = piles.get(bj);
            sb.append(pi.unsignedVal).append(' ').append(pj.unsignedVal).append('\n');
            long ns;
            if (pi.signedVal * pj.signedVal < 0) ns = pi.signedVal + pj.signedVal;
            else if (pi.signedVal * pj.signedVal > 0) {
                ns = Math.abs(pi.signedVal) >= Math.abs(pj.signedVal)
                        ? pi.signedVal - pj.signedVal : pj.signedVal - pi.signedVal;
            } else {
                ns = pi.signedVal + pj.signedVal;
            }
            piles.remove(bj);
            piles.remove(bi);
            piles.add(new Pile(ns, Math.abs(ns)));
        }
        if (piles.get(0).unsignedVal != 0) {
            System.out.print("-1\n");
            return;
        }
        System.out.print(sb);
    }

    static final class FastIn {
        private final DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

        int nextInt() throws IOException { return (int) nextLong(); }

        long nextLong() throws IOException {
            int c;
            do { c = in.read(); } while (c != -1 && (c < '0' || c > '9') && c != '-');
            boolean neg = false;
            if (c == '-') { neg = true; c = in.read(); }
            long val = 0;
            while (c >= '0' && c <= '9') { val = val * 10 + (c - '0'); c = in.read(); }
            return neg ? -val : val;
        }
    }
}
