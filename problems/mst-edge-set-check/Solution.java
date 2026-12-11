import java.io.*;
import java.util.*;

/** Reference solution: MST Edge Set Check (CSES 3408). MST + per-set matching. */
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

    static final class Change {
        final int child, parentRoot, sizeBefore;

        Change(int child, int parentRoot, int sizeBefore) {
            this.child = child;
            this.parentRoot = parentRoot;
            this.sizeBefore = sizeBefore;
        }
    }

    // Rollback DSU (union by size, no path compression) for per-set checks.
    static int[] rParent, rSize;
    static ArrayList<Change> hist = new ArrayList<>();

    static int findR(int x) {
        while (rParent[x] != x) x = rParent[x];
        return x;
    }

    static boolean unionR(int a, int b) {
        a = findR(a);
        b = findR(b);
        if (a == b) return false;
        if (rSize[a] < rSize[b]) {
            int t = a;
            a = b;
            b = t;
        }
        hist.add(new Change(b, a, rSize[a]));
        rParent[b] = a;
        rSize[a] += rSize[b];
        return true;
    }

    static void rollback(int target) {
        while (hist.size() > target) {
            Change c = hist.remove(hist.size() - 1);
            rParent[c.child] = c.child;
            rSize[c.parentRoot] = c.sizeBefore;
        }
    }

    static final class MstEdge {
        final int to, w, id;

        MstEdge(int to, int w, int id) {
            this.to = to;
            this.w = w;
            this.id = id;
        }
    }

    static final int LOG = 19;
    static int[][] upTable;
    static int[] depthArr, parentNode;
    static ArrayList<ArrayList<Integer>> curAdjL;
    static int[] matchR, seenR;
    static int visToken;
    static ArrayList<Integer> touched;

    static int lca(int u, int v) {
        if (depthArr[u] < depthArr[v]) {
            int t = u;
            u = v;
            v = t;
        }
        int diff = depthArr[u] - depthArr[v];
        for (int j = 0; j < LOG; j++) {
            if (((diff >> j) & 1) == 1) u = upTable[j][u];
        }
        if (u == v) return u;
        for (int j = LOG - 1; j >= 0; j--) {
            if (upTable[j][u] != upTable[j][v]) {
                u = upTable[j][u];
                v = upTable[j][v];
            }
        }
        return parentNode[u];
    }

    static boolean dfsMatch(int u) {
        for (int child : curAdjL.get(u)) {
            if (seenR[child] == visToken) continue;
            seenR[child] = visToken;
            if (matchR[child] == -1 || dfsMatch(matchR[child])) {
                if (matchR[child] == -1) touched.add(child);
                matchR[child] = u;
                return true;
            }
        }
        return false;
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        int q = in.nextInt();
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
        List<MstEdge>[] treeAdj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) treeAdj[i] = new ArrayList<>();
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
                treeAdj[eu[idx]].add(new MstEdge(ev[idx], ew[idx], idx));
                treeAdj[ev[idx]].add(new MstEdge(eu[idx], ew[idx], idx));
            }
        }

        parentNode = new int[n + 1];
        depthArr = new int[n + 1];
        int[] edgeWeightToParent = new int[n + 1];
        int[] childOfEdge = new int[m];
        Arrays.fill(childOfEdge, -1);
        {
            boolean[] seen = new boolean[n + 1];
            int[] stack = new int[Math.max(n, 1)];
            int sp = 0;
            seen[1] = true;
            parentNode[1] = 1;
            stack[sp++] = 1;
            while (sp > 0) {
                int u = stack[--sp];
                for (MstEdge e : treeAdj[u]) {
                    if (!seen[e.to]) {
                        seen[e.to] = true;
                        parentNode[e.to] = u;
                        depthArr[e.to] = depthArr[u] + 1;
                        edgeWeightToParent[e.to] = e.w;
                        childOfEdge[e.id] = e.to;
                        stack[sp++] = e.to;
                    }
                }
            }
        }
        upTable = new int[LOG][n + 1];
        for (int v = 1; v <= n; v++) upTable[0][v] = parentNode[v];
        for (int j = 1; j < LOG; j++) {
            for (int v = 1; v <= n; v++) {
                upTable[j][v] = upTable[j - 1][ upTable[j - 1][v] ];
            }
        }

        rParent = new int[n + 1];
        rSize = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            rParent[i] = i;
            rSize[i] = 1;
        }
        hist = new ArrayList<>();
        matchR = new int[n + 1];
        seenR = new int[n + 1];
        int[] treeEdgeStamp = new int[n + 1];
        Arrays.fill(matchR, -1);
        int visCounter = 0;
        int setToken = 0;

        StringBuilder sb = new StringBuilder();
        for (int qi = 0; qi < q; qi++) {
            int s = in.nextInt();
            int[] setIds = new int[s];
            for (int i = 0; i < s; i++) setIds[i] = in.nextInt() - 1;
            setToken++;
            int checkpoint = hist.size();
            boolean acyclic = true;
            ArrayList<Integer> nonTree = new ArrayList<>();
            for (int eid : setIds) {
                if (inMst[eid]) {
                    treeEdgeStamp[childOfEdge[eid]] = setToken;
                } else {
                    nonTree.add(eid);
                }
                if (!unionR(eu[eid], ev[eid])) acyclic = false;
            }
            boolean ok = false;
            if (acyclic) {
                int L = nonTree.size();
                curAdjL = new ArrayList<>(L);
                for (int i = 0; i < L; i++) curAdjL.add(new ArrayList<>());
                for (int i = 0; i < L; i++) {
                    int eid = nonTree.get(i);
                    int u = eu[eid], v = ev[eid], w = ew[eid];
                    int wLca = lca(u, v);
                    for (int x = u; depthArr[x] > depthArr[wLca]; x = parentNode[x]) {
                        if (edgeWeightToParent[x] == w && treeEdgeStamp[x] != setToken) {
                            curAdjL.get(i).add(x);
                        }
                    }
                    for (int x = v; depthArr[x] > depthArr[wLca]; x = parentNode[x]) {
                        if (edgeWeightToParent[x] == w && treeEdgeStamp[x] != setToken) {
                            curAdjL.get(i).add(x);
                        }
                    }
                }
                touched = new ArrayList<>();
                ok = true;
                for (int i = 0; i < L; i++) {
                    visCounter++;
                    visToken = visCounter;
                    if (!dfsMatch(i)) {
                        ok = false;
                        break;
                    }
                }
                for (int child : touched) matchR[child] = -1;
            }
            rollback(checkpoint);
            sb.append(ok ? "YES\n" : "NO\n");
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
