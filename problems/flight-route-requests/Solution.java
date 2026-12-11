import java.io.*;
import java.util.*;

/** Reference solution: Flight Route Requests (CSES 1699). SCCs + transitive reduction. */
public class Main {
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
        int[] reqA = new int[m];
        int[] reqB = new int[m];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            reqA[i] = a;
            reqB[i] = b;
            adj[a].add(b);
            radj[b].add(a);
        }

        // Kosaraju first pass (iterative frames) for finishing times.
        boolean[] used = new boolean[n + 1];
        int[] iterIdx = new int[n + 1];
        int[] order = new int[n];
        int ordCnt = 0;
        int[] stack = new int[Math.max(n, 1)];
        for (int s = 1; s <= n; s++) {
            if (used[s]) continue;
            int sp = 0;
            used[s] = true;
            stack[sp++] = s;
            while (sp > 0) {
                int u = stack[sp - 1];
                if (iterIdx[u] < adj[u].size()) {
                    int v = adj[u].get(iterIdx[u]++);
                    if (!used[v]) {
                        used[v] = true;
                        stack[sp++] = v;
                    }
                } else {
                    sp--;
                    order[ordCnt++] = u;
                }
            }
        }

        // Second pass on the reversed graph assigns the components.
        int[] comp = new int[n + 1];
        Arrays.fill(comp, -1);
        int[] compSize = new int[n];
        int compCnt = 0;
        int[] stack2 = new int[Math.max(n, 1)];
        for (int i = n - 1; i >= 0; i--) {
            int s = order[i];
            if (comp[s] != -1) continue;
            int sp = 0;
            int sz = 0;
            comp[s] = compCnt;
            stack2[sp++] = s;
            while (sp > 0) {
                int u = stack2[--sp];
                sz++;
                for (int v : radj[u]) {
                    if (comp[v] == -1) {
                        comp[v] = compCnt;
                        stack2[sp++] = v;
                    }
                }
            }
            compSize[compCnt++] = sz;
        }
        int C = compCnt;

        // Condensation DAG edges (deduplicated).
        long[] packed = new long[m];
        int packedCnt = 0;
        for (int i = 0; i < m; i++) {
            int ca = comp[reqA[i]];
            int cb = comp[reqB[i]];
            if (ca != cb) packed[packedCnt++] = ((long) ca << 32) | (cb & 0xffffffffL);
        }
        Arrays.sort(packed, 0, packedCnt);
        List<Integer>[] compAdj = new ArrayList[C];
        for (int i = 0; i < C; i++) compAdj[i] = new ArrayList<>();
        int[] indeg = new int[C];
        long prevKey = -1;
        for (int i = 0; i < packedCnt; i++) {
            if (packed[i] == prevKey) continue;
            prevKey = packed[i];
            int ca = (int) (packed[i] >> 32);
            int cb = (int) packed[i];
            compAdj[ca].add(cb);
            indeg[cb]++;
        }

        // Kahn topological order of the condensation DAG.
        int[] predRemaining = indeg.clone();
        int[] topo = new int[C];
        int[] queue = new int[Math.max(C, 1)];
        int qh = 0, qt = 0, tc = 0;
        for (int i = 0; i < C; i++) {
            if (indeg[i] == 0) queue[qt++] = i;
        }
        while (qh < qt) {
            int u = queue[qh++];
            topo[tc++] = u;
            for (int v : compAdj[u]) {
                if (--indeg[v] == 0) queue[qt++] = v;
            }
        }

        long answer = 0;
        for (int i = 0; i < C; i++) {
            if (compSize[i] > 1) answer += compSize[i];
        }

        // Transitive reduction of the condensation DAG with bitsets in
        // reverse topological order. Edge u -> v is redundant exactly
        // when v is also reachable from u through a different successor.
        int words = (C + 63) / 64;
        long[][] bits = new long[C][];
        long[] seenOnce = new long[words];
        long[] seenTwice = new long[words];
        for (int ti = C - 1; ti >= 0; ti--) {
            int u = topo[ti];
            List<Integer> succ = compAdj[u];
            long[] own = new long[words];
            for (int v : succ) {
                long[] bv = bits[v];
                for (int w = 0; w < words; w++) own[w] |= bv[w];
            }
            if (succ.size() <= 1) {
                answer += succ.size();
            } else if (succ.size() <= 128) {
                for (int v : succ) {
                    boolean redundant = false;
                    for (int wnode : succ) {
                        if (wnode == v) continue;
                        if (((bits[wnode][v >> 6] >> (v & 63)) & 1L) != 0) {
                            redundant = true;
                            break;
                        }
                    }
                    if (!redundant) answer++;
                }
            } else {
                Arrays.fill(seenOnce, 0);
                Arrays.fill(seenTwice, 0);
                for (int wnode : succ) {
                    long[] bv = bits[wnode];
                    for (int w = 0; w < words; w++) {
                        seenTwice[w] |= seenOnce[w] & bv[w];
                        seenOnce[w] |= bv[w];
                    }
                }
                for (int v : succ) {
                    if ((((seenTwice[v >> 6] >> (v & 63)) & 1L) == 0)) answer++;
                }
            }
            own[u >> 6] |= 1L << (u & 63);
            for (int v : succ) {
                if (--predRemaining[v] == 0) bits[v] = null;
            }
            if (predRemaining[u] > 0) bits[u] = own;
        }

        System.out.print(answer + "\n");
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
