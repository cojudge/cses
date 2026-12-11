import java.io.*;
import java.util.*;

/** Reference solution: Third Permutation (CSES 3422). */
public class Main {
    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] a = new int[n];
        int[] b = new int[n];
        for (int i = 0; i < n; i++) a[i] = nextInt(in);
        for (int i = 0; i < n; i++) b[i] = nextInt(in);

        // Relabel positions by their a value: position pos[v] holds the
        // value v in a, and d[v] = b at that position is a derangement.
        int[] posOfValue = new int[n + 1];
        for (int i = 0; i < n; i++) posOfValue[a[i]] = i;
        int[] d = new int[n + 1];
        for (int v = 1; v <= n; v++) d[v] = b[posOfValue[v]];

        // Cycles of d, with the long cycles (length >= 3) first.
        List<List<Integer>> longCycles = new ArrayList<>();
        List<List<Integer>> twoCycles = new ArrayList<>();
        boolean[] seen = new boolean[n + 1];
        for (int v = 1; v <= n; v++) {
            if (seen[v]) continue;
            List<Integer> cycle = new ArrayList<>();
            int cur = v;
            while (!seen[cur]) {
                seen[cur] = true;
                cycle.add(cur);
                cur = d[cur];
            }
            if (cycle.size() == 2) twoCycles.add(cycle);
            else longCycles.add(cycle);
        }

        if (n == 2) {
            System.out.println("IMPOSSIBLE");
            return;
        }

        // Concatenate all cycles and let c take the predecessor in this
        // grand cycle. That works except on 2-cycles, handled below.
        List<Integer> grand = new ArrayList<>();
        for (List<Integer> cycle : longCycles) grand.addAll(cycle);
        for (List<Integer> cycle : twoCycles) grand.addAll(cycle);
        int[] indexInGrand = new int[n + 1];
        for (int i = 0; i < grand.size(); i++) indexInGrand[grand.get(i)] = i;

        int[] c = new int[n + 1];
        for (int i = 0; i < grand.size(); i++) {
            c[grand.get(i)] = grand.get((i - 1 + grand.size()) % grand.size());
        }

        if (twoCycles.size() >= 2) {
            // Rotate the c values among the second elements of the
            // 2-cycles: each receives the pair-partner of another cycle.
            int m = twoCycles.size();
            int[] bad = new int[m];
            int[] old = new int[m];
            for (int j = 0; j < m; j++) {
                bad[j] = twoCycles.get(j).get(1);
                old[j] = c[bad[j]];
            }
            for (int j = 0; j < m; j++) c[bad[j]] = old[(j + 1) % m];
        } else if (twoCycles.size() == 1) {
            // Swap c values between the 2-cycle's second element and
            // the last element of the preceding long cycle; both stay
            // within their allowed values.
            int x = twoCycles.get(0).get(0);
            int y = twoCycles.get(0).get(1);
            int p = grand.get((indexInGrand[x] - 1 + grand.size()) % grand.size());
            int tmp = c[y];
            c[y] = c[p];
            c[p] = tmp;
        }

        StringBuilder out = new StringBuilder();
        for (int i = 0; i < n; i++) {
            if (i > 0) out.append(' ');
            out.append(c[a[i]]);
        }
        System.out.println(out);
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
