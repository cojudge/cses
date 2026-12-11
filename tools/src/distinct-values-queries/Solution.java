import java.io.*;
import java.util.*;

/** Reference solution: Distinct Values Queries (CSES 1734). Offline by right end; Fenwick over last occurrences. */
public class Main {
    static int n;
    static int[] bit;

    static void add(int i, int d) { for (; i <= n; i += i & -i) bit[i] += d; }
    static int sum(int i) { int s = 0; for (; i > 0; i -= i & -i) s += bit[i]; return s; }

    public static void main(String[] args) throws IOException {
        n = nextInt();
        int q = nextInt();
        int[] x = new int[n + 1];
        for (int i = 1; i <= n; i++) x[i] = nextInt();
        int[] qa = new int[q], qb = new int[q];
        Integer[] order = new Integer[q];
        for (int i = 0; i < q; i++) { qa[i] = nextInt(); qb[i] = nextInt(); order[i] = i; }
        Arrays.sort(order, (u, v) -> qb[u] - qb[v]);
        bit = new int[n + 1];
        HashMap<Integer, Integer> last = new HashMap<>();
        int[] ans = new int[q];
        int p = 0;
        for (int id : order) {
            while (p < qb[id]) {
                p++;
                Integer prev = last.put(x[p], p);
                if (prev != null) add(prev, -1);
                add(p, 1);
            }
            ans[id] = sum(qb[id]) - sum(qa[id] - 1);
        }
        StringBuilder sb = new StringBuilder();
        for (int v : ans) sb.append(v).append('\n');
        System.out.print(sb);
    }

    static DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));

    static int nextInt() throws IOException {
        int r = 0, b = in.read();
        while (b != '-' && (b < '0' || b > '9')) b = in.read();
        boolean neg = b == '-';
        if (neg) b = in.read();
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return neg ? -r : r;
    }
}
