import java.io.*;
import java.util.*;

/** Reference solution: Swap Round Sorting (CSES 1698). Cycle reflections in two rounds. */
public class Main {
    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int[] x = new int[n + 1];
        for (int i = 1; i <= n; i++) x[i] = in.nextInt();

        // Cycles of i -> x[i]. Length 1: nothing. Length 2: one round.
        // Longer: round 1 applies tau(j) = -j (mod L) on cycle positions,
        // round 2 applies sigma(j) = 1 - j (mod L); both are involutions
        // (disjoint swaps) and sigma(tau(j)) = j + 1 rotates the cycle
        // into place. Two rounds are clearly necessary for L >= 3.
        ArrayList<int[]> round1 = new ArrayList<>();
        ArrayList<int[]> round2 = new ArrayList<>();
        boolean[] seen = new boolean[n + 1];
        boolean needSecond = false;
        int[] cyc = new int[Math.max(n, 1)];
        for (int s = 1; s <= n; s++) {
            if (seen[s]) continue;
            int L = 0;
            for (int cur = s; !seen[cur]; cur = x[cur]) {
                seen[cur] = true;
                cyc[L++] = cur;
            }
            if (L <= 1) continue;
            if (L == 2) {
                round1.add(new int[]{cyc[0], cyc[1]});
                continue;
            }
            needSecond = true;
            boolean[] used = new boolean[L];
            for (int j = 0; j < L; j++) {
                int t = (L - j) % L;
                if (t > j && !used[j]) {
                    round1.add(new int[]{cyc[j], cyc[t]});
                    used[j] = used[t] = true;
                }
            }
            Arrays.fill(used, false);
            for (int j = 0; j < L; j++) {
                int t = (1 - j) % L;
                if (t < 0) t += L;
                if (t > j && !used[j]) {
                    round2.add(new int[]{cyc[j], cyc[t]});
                    used[j] = used[t] = true;
                }
            }
        }

        int k = needSecond ? 2 : (round1.isEmpty() ? 0 : 1);
        StringBuilder sb = new StringBuilder();
        sb.append(k).append('\n');
        ArrayList<ArrayList<int[]>> rounds = new ArrayList<>();
        rounds.add(round1);
        rounds.add(round2);
        for (int r = 0; r < k; r++) {
            ArrayList<int[]> swaps = rounds.get(r);
            sb.append(swaps.size());
            for (int[] pr : swaps) sb.append(' ').append(pr[0]).append(' ').append(pr[1]);
            sb.append('\n');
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
