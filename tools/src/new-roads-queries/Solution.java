import java.io.*;
import java.util.*;

/** Reference solution: New Roads Queries (CSES 2101). Parallel binary search + DSU. */
public class Main {
    static int find(int[] parent, int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int q = in.nextInt();
        int[] eu = new int[m + 1];
        int[] ev = new int[m + 1];
        for (int d = 1; d <= m; d++) {
            eu[d] = in.nextInt();
            ev[d] = in.nextInt();
        }
        int[] qa = new int[q];
        int[] qb = new int[q];
        for (int i = 0; i < q; i++) {
            qa[i] = in.nextInt();
            qb[i] = in.nextInt();
        }

        // Parallel binary search: connectivity by day t is monotone, so
        // each query's answer lies in [lo, hi]. In each round, queries are
        // grouped by their midpoint day and the roads are swept once with
        // a DSU.
        int[] lo = new int[q];
        int[] hi = new int[q];
        int[] ans = new int[q];
        Arrays.fill(hi, m);
        Arrays.fill(ans, -1);
        @SuppressWarnings("unchecked")
        ArrayList<Integer>[] buckets = new ArrayList[m + 1];

        int[] parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int iter = 0; iter < 25; iter++) {
            boolean any = false;
            for (int i = 0; i < q; i++) {
                if (lo[i] <= hi[i]) {
                    any = true;
                    int mid = lo[i] + (hi[i] - lo[i]) / 2;
                    if (buckets[mid] == null) buckets[mid] = new ArrayList<>();
                    buckets[mid].add(i);
                }
            }
            if (!any) break;

            for (int i = 1; i <= n; i++) {
                parent[i] = i;
                size[i] = 1;
            }
            for (int day = 0; day <= m; day++) {
                if (day > 0) {
                    int a = find(parent, eu[day]);
                    int b = find(parent, ev[day]);
                    if (a != b) {
                        if (size[a] < size[b]) {
                            int t = a;
                            a = b;
                            b = t;
                        }
                        parent[b] = a;
                        size[a] += size[b];
                    }
                }
                ArrayList<Integer> bucket = buckets[day];
                if (bucket != null) {
                    for (int qi : bucket) {
                        if (find(parent, qa[qi]) == find(parent, qb[qi])) {
                            ans[qi] = day;
                            hi[qi] = day - 1;
                        } else {
                            lo[qi] = day + 1;
                        }
                    }
                    buckets[day] = null;
                }
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int v : ans) sb.append(v).append('\n');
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
