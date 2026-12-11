import java.io.*;
import java.util.*;

/** Reference solution: MST Edge Cost (CSES 3409). MST + binary lifting path maximum. */
public class Main {
    static int findCompress(int[] parent, int x) {
        int root = x;
        while (parent[root] != root) root = parent[root];
        while (parent[x] != x) {
            int nxt = parent[x];
            parent[x] = root;
            x = nxt;
        }
        return root;
    }

    static final class MstEdge {
        final int to;
        final int w;

        MstEdge(int to, int w) {
            this.to = to;
            this.w = w;
        }
    }

    static final int LOG = 19;
    static int[][] upTable, mxTable;
    static int[] depthArr;

    static int pathMax(int u, int v) {
        int res = 0;
        if (depthArr[u] < depthArr[v]) {
            int t = u;
            u = v;
            v = t;
        }
        int diff = depthArr[u] - depthArr[v];
        for (int j = 0; j < LOG; j++) {
            if (((diff >> j) & 1) == 1) {
                res = Math.max(res, mxTable[j][u]);
                u = upTable[j][u];
            }
        }
        if (u == v) return res;
        for (int j = LOG - 1; j >= 0; j--) {
            if (upTable[j][u] != upTable[j][v]) {
                res = Math.max(res, Math.max(mxTable[j][u], mxTable[j][v]));
                u = upTable[j][u];
                v = upTable[j][v];
            }
        }
        res = Math.max(res, Math.max(mxTable[0][u], mxTable[0][v]));
        return res;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int[] eu = new int[m];
        int[] ev = new int[m];
        int[] ew = new int[m];
        for (int i = 0; i < m; i++) {
            eu[i] = in.nextInt();
            ev[i] = in.nextInt();
            ew[i] = in.nextInt();
        }

        Integer[] order = new Integer[m];
        for (int i = 0; i < m; i++) order[i] = i;
        final int[] weights = ew;
        Arrays.sort(order, (a, b) -> Integer.compare(weights[a], weights[b]));

        int[] dsuParent = new int[n + 1];
        int[] dsuSize = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            dsuParent[i] = i;
            dsuSize[i] = 1;
        }
        boolean[] inMst = new boolean[m];
        List<MstEdge>[] tree = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) tree[i] = new ArrayList<>();
        long total = 0;
        for (int idx : order) {
            int ra = findCompress(dsuParent, eu[idx]);
            int rb = findCompress(dsuParent, ev[idx]);
            if (ra != rb) {
                if (dsuSize[ra] < dsuSize[rb]) {
                    int t = ra;
                    ra = rb;
                    rb = t;
                }
                dsuParent[rb] = ra;
                dsuSize[ra] += dsuSize[rb];
                inMst[idx] = true;
                total += ew[idx];
                tree[eu[idx]].add(new MstEdge(ev[idx], ew[idx]));
                tree[ev[idx]].add(new MstEdge(eu[idx], ew[idx]));
            }
        }

        upTable = new int[LOG][n + 1];
        mxTable = new int[LOG][n + 1];
        depthArr = new int[n + 1];
        {
            boolean[] seen = new boolean[n + 1];
            int[] stack = new int[Math.max(n, 1)];
            int sp = 0;
            seen[1] = true;
            upTable[0][1] = 1;
            stack[sp++] = 1;
            while (sp > 0) {
                int u = stack[--sp];
                for (MstEdge e : tree[u]) {
                    if (!seen[e.to]) {
                        seen[e.to] = true;
                        depthArr[e.to] = depthArr[u] + 1;
                        upTable[0][e.to] = u;
                        mxTable[0][e.to] = e.w;
                        stack[sp++] = e.to;
                    }
                }
            }
        }
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                int mid = upTable[j - 1][v];
                upTable[j][v] = mid == 0 ? v : upTable[j - 1][mid];
                mxTable[j][v] = Math.max(mxTable[j - 1][v], mid == 0 ? 0 : mxTable[j - 1][mid]);
            }
        }

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < m; i++) {
            long ans = inMst[i] ? total : total + ew[i] - pathMax(eu[i], ev[i]);
            sb.append(ans).append('\n');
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
