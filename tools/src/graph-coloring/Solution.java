import java.util.*;

/** Reference solution: Graph Coloring (CSES 3308). Subset DP over independent sets, O(3^n). */
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), m = sc.nextInt();
        int[] nb = new int[n];
        for (int i = 0; i < m; i++) { int a = sc.nextInt() - 1, b = sc.nextInt() - 1; nb[a] |= 1 << b; nb[b] |= 1 << a; }
        int full = (1 << n) - 1;
        boolean[] indep = new boolean[full + 1];
        indep[0] = true;
        for (int s = 1; s <= full; s++) {
            int low = Integer.numberOfTrailingZeros(s), rest = s & (s - 1);
            indep[s] = indep[rest] && (nb[low] & rest) == 0;
        }
        int[] best = new int[full + 1], pick = new int[full + 1];
        for (int s = 1; s <= full; s++) {
            int lowBit = s & -s, rest = s ^ lowBit;
            best[s] = Integer.MAX_VALUE;
            // independent sets I with lowBit in I and I subset of s: I = lowBit | sub, sub subset of rest
            for (int sub = rest; ; sub = (sub - 1) & rest) {
                int I = sub | lowBit;
                if (indep[I] && best[s ^ I] + 1 < best[s]) { best[s] = best[s ^ I] + 1; pick[s] = I; }
                if (sub == 0) break;
            }
        }
        int[] color = new int[n];
        int c = 0;
        for (int s = full; s != 0; s ^= pick[s]) {
            c++;
            for (int v = 0; v < n; v++) if ((pick[s] >> v & 1) == 1) color[v] = c;
        }
        StringBuilder sb = new StringBuilder();
        sb.append(best[full]).append('\n');
        for (int v = 0; v < n; v++) sb.append(color[v]).append(v == n - 1 ? '\n' : ' ');
        System.out.print(sb);
    }
}
