import java.io.*;
import java.util.*;

/** Reference solution: Critical Cities (CSES 1703). Lengauer-Tarjan dominators. */
public class Main {
    static final class Dominators {
        int[] semi, idom, dsu, label;
        int[] pathScratch;

        int evalNode(int x) {
            if (dsu[x] == x) return label[x];
            int pathLen = 0;
            int cur = x;
            while (dsu[cur] != cur) {
                pathScratch[pathLen++] = cur;
                cur = dsu[cur];
            }
            int rootd = cur;
            int best = label[rootd];
            for (int pi = pathLen - 1; pi >= 0; pi--) {
                int node = pathScratch[pi];
                if (semi[label[node]] < semi[best]) best = label[node];
                label[node] = best;
                dsu[node] = rootd;
            }
            return best;
        }

        static int[] compute(List<Integer>[] g, List<Integer>[] rg, int n, int root) {
            // Iterative DFS numbering from root.
            int[] dfsNum = new int[n + 1];
            int[] vertex = new int[n + 1];
            int[] parent = new int[n + 1];
            int timer = 1;
            dfsNum[root] = 1;
            vertex[1] = root;
            parent[1] = 0;
            int[] iterIdx = new int[n + 1];
            int[] stack = new int[Math.max(n, 1)];
            int sp = 0;
            stack[sp++] = root;
            while (sp > 0) {
                int u = stack[sp - 1];
                if (iterIdx[u] < g[u].size()) {
                    int v = g[u].get(iterIdx[u]++);
                    if (dfsNum[v] == 0) {
                        ++timer;
                        dfsNum[v] = timer;
                        vertex[timer] = v;
                        parent[timer] = dfsNum[u];
                        stack[sp++] = v;
                    }
                } else {
                    sp--;
                }
            }
            int R = timer;

            Dominators lt = new Dominators();
            lt.semi = new int[R + 1];
            lt.idom = new int[R + 1];
            lt.dsu = new int[R + 1];
            lt.label = new int[R + 1];
            lt.pathScratch = new int[R + 2];
            for (int i = 1; i <= R; i++) {
                lt.semi[i] = i;
                lt.dsu[i] = i;
                lt.label[i] = i;
            }
            @SuppressWarnings("unchecked")
            ArrayList<Integer>[] bucket = new ArrayList[R + 1];
            for (int i = 1; i <= R; i++) bucket[i] = new ArrayList<>();

            for (int i = R; i >= 2; i--) {
                int w = vertex[i];
                for (int pnode : rg[w]) {
                    int pn = dfsNum[pnode];
                    if (pn == 0) continue;
                    int u = lt.evalNode(pn);
                    if (lt.semi[u] < lt.semi[i]) lt.semi[i] = lt.semi[u];
                }
                bucket[lt.semi[i]].add(i);
                lt.dsu[i] = parent[i];
                int p = parent[i];
                while (!bucket[p].isEmpty()) {
                    int v = bucket[p].remove(bucket[p].size() - 1);
                    int u = lt.evalNode(v);
                    lt.idom[v] = lt.semi[u] < lt.semi[v] ? u : p;
                }
            }
            lt.idom[1] = 1;
            for (int i = 2; i <= R; i++) {
                if (lt.idom[i] != lt.semi[i]) lt.idom[i] = lt.idom[lt.idom[i]];
            }

            int[] idomByNode = new int[n + 1];
            for (int i = 1; i <= R; i++) idomByNode[vertex[i]] = vertex[lt.idom[i]];
            return idomByNode;
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        List<Integer>[] radj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) {
            adj[i] = new ArrayList<>();
            radj[i] = new ArrayList<>();
        }
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            adj[a].add(b);
            radj[b].add(a);
        }

        // Critical = dominators of n from 1 intersected with
        // postdominators of 1 (dominators of 1 in the reversed graph).
        int[] idomF = Dominators.compute(adj, radj, n, 1);
        int[] idomR = Dominators.compute(radj, adj, n, n);

        boolean[] inF = new boolean[n + 1];
        boolean[] inR = new boolean[n + 1];
        for (int cur = n; cur != 0; ) {
            inF[cur] = true;
            if (cur == 1) break;
            cur = idomF[cur];
        }
        for (int cur = 1; cur != 0; ) {
            inR[cur] = true;
            if (cur == n) break;
            cur = idomR[cur];
        }
        StringBuilder sb = new StringBuilder();
        int k = 0;
        for (int v = 1; v <= n; v++) if (inF[v] && inR[v]) k++;
        sb.append(k).append('\n');
        boolean first = true;
        for (int v = 1; v <= n; v++) {
            if (inF[v] && inR[v]) {
                if (!first) sb.append(' ');
                sb.append(v);
                first = false;
            }
        }
        if (k > 0) sb.append('\n');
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
