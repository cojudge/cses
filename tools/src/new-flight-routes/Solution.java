import java.io.*;
import java.util.*;

/** Reference solution: New Flight Routes (CSES 1685). SCCs + matching construction. */
public class Main {
    static final class Dinic {
        static final class Edge {
            int to, rev, cap;

            Edge(int to, int rev, int cap) {
                this.to = to;
                this.rev = rev;
                this.cap = cap;
            }
        }

        static final class Ref {
            final int from, idx;

            Ref(int from, int idx) {
                this.from = from;
                this.idx = idx;
            }
        }

        final int n;
        final ArrayList<Edge>[] graph;
        final int[] level, it;

        @SuppressWarnings("unchecked")
        Dinic(int n) {
            this.n = n;
            this.graph = new ArrayList[n];
            for (int i = 0; i < n; i++) graph[i] = new ArrayList<>();
            this.level = new int[n];
            this.it = new int[n];
        }

        Ref addEdge(int fr, int to, int cap) {
            int idx = graph[fr].size();
            int revIdx = graph[to].size();
            graph[fr].add(new Edge(to, revIdx, cap));
            graph[to].add(new Edge(fr, idx, 0));
            return new Ref(fr, idx);
        }

        boolean bfs(int s, int t) {
            Arrays.fill(level, -1);
            int[] queue = new int[n];
            int qh = 0, qt = 0;
            level[s] = 0;
            queue[qt++] = s;
            while (qh < qt) {
                int v = queue[qh++];
                for (Edge e : graph[v]) {
                    if (e.cap > 0 && level[e.to] < 0) {
                        level[e.to] = level[v] + 1;
                        queue[qt++] = e.to;
                    }
                }
            }
            return level[t] >= 0;
        }

        int dfs(int v, int t, int f) {
            if (v == t) return f;
            for (int i = it[v]; i < graph[v].size(); i++) {
                it[v] = i;
                Edge e = graph[v].get(i);
                if (e.cap > 0 && level[v] < level[e.to]) {
                    int d = dfs(e.to, t, Math.min(f, e.cap));
                    if (d > 0) {
                        e.cap -= d;
                        graph[e.to].get(e.rev).cap += d;
                        return d;
                    }
                }
            }
            return 0;
        }

        int maxFlow(int s, int t) {
            int flow = 0;
            while (bfs(s, t)) {
                Arrays.fill(it, 0);
                int f;
                while ((f = dfs(s, t, 1000000000)) > 0) flow += f;
            }
            return flow;
        }

        int edgeFlow(Ref ref, int initCap) {
            return initCap - graph[ref.from].get(ref.idx).cap;
        }

        void consumeFlow(Ref ref) {
            graph[ref.from].get(ref.idx).cap++;
        }
    }

    static final class CompEdgeRef {
        final Dinic.Ref ref;
        final int to;

        CompEdgeRef(Dinic.Ref ref, int to) {
            this.ref = ref;
            this.to = to;
        }
    }

    public static void main(String[] args) throws Exception {
        Thread thread = new Thread(null, () -> {
            try {
                run();
            } catch (IOException e) {
                throw new UncheckedIOException(e);
            }
        }, "main", 1 << 27);
        thread.start();
        thread.join();
    }

    static void run() throws IOException {
        FastIn in = new FastIn();
        int n = in.nextInt();
        int m = in.nextInt();
        List<Integer>[] adj = new ArrayList[n + 1];
        List<Integer>[] radj = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) {
            adj[i] = new ArrayList<>();
            radj[i] = new ArrayList<>();
        }
        int[] eu = new int[m];
        int[] ev = new int[m];
        for (int i = 0; i < m; i++) {
            int a = in.nextInt();
            int b = in.nextInt();
            eu[i] = a;
            ev[i] = b;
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
        // Second pass assigns components.
        int[] comp = new int[n + 1];
        Arrays.fill(comp, -1);
        int[] compRep = new int[n];
        int compCnt = 0;
        int[] stack2 = new int[Math.max(n, 1)];
        for (int i = n - 1; i >= 0; i--) {
            int s = order[i];
            if (comp[s] != -1) continue;
            int sp = 0;
            comp[s] = compCnt;
            compRep[compCnt] = s;
            stack2[sp++] = s;
            while (sp > 0) {
                int u = stack2[--sp];
                for (int v : radj[u]) {
                    if (comp[v] == -1) {
                        comp[v] = compCnt;
                        stack2[sp++] = v;
                    }
                }
            }
            compCnt++;
        }
        int C = compCnt;
        if (C == 1) {
            System.out.print("0\n");
            return;
        }

        // Condensation DAG (deduplicated edges packed into longs).
        long[] packed = new long[m];
        int packedCnt = 0;
        for (int i = 0; i < m; i++) {
            int ca = comp[eu[i]], cb = comp[ev[i]];
            if (ca != cb) packed[packedCnt++] = ((long) ca << 32) | (cb & 0xffffffffL);
        }
        Arrays.sort(packed, 0, packedCnt);
        ArrayList<Integer>[] compAdj = new ArrayList[C];
        for (int i = 0; i < C; i++) compAdj[i] = new ArrayList<>();
        int[] indeg = new int[C];
        int[] outdeg = new int[C];
        ArrayList<int[]> compEdges = new ArrayList<>();
        long prevKey = -1;
        for (int i = 0; i < packedCnt; i++) {
            if (packed[i] == prevKey) continue;
            prevKey = packed[i];
            int ca = (int) (packed[i] >> 32);
            int cb = (int) packed[i];
            compAdj[ca].add(cb);
            indeg[cb]++;
            outdeg[ca]++;
            compEdges.add(new int[]{ca, cb});
        }
        ArrayList<Integer> sources = new ArrayList<>();
        ArrayList<Integer> sinks = new ArrayList<>();
        boolean[] isSink = new boolean[C];
        for (int c = 0; c < C; c++) {
            if (indeg[c] == 0) sources.add(c);
            if (outdeg[c] == 0) {
                sinks.add(c);
                isSink[c] = true;
            }
        }

        // Maximum source-to-sink reachability matching via Dinic flow on
        // the condensation DAG (super-source -> sources cap 1, sink comps
        // -> super-sink cap 1, condensation edges cap INF).
        ArrayList<int[]> pairs = new ArrayList<>();
        if (Math.min(sources.size(), sinks.size()) == 1) {
            pairs.add(new int[]{sources.get(0), sinks.get(0)});
        } else {
            int SS = 0, TT = 1;
            Dinic dinic = new Dinic(C + 2);
            int infCap = C + 5;
            Dinic.Ref[] sourceRef = new Dinic.Ref[C];
            Dinic.Ref[] sinkRef = new Dinic.Ref[C];
            for (int s : sources) sourceRef[s] = dinic.addEdge(SS, s + 2, 1);
            for (int t : sinks) sinkRef[t] = dinic.addEdge(t + 2, TT, 1);
            @SuppressWarnings("unchecked")
            ArrayList<CompEdgeRef>[] compEdgeRefs = new ArrayList[C];
            for (int i = 0; i < C; i++) compEdgeRefs[i] = new ArrayList<>();
            for (int[] e : compEdges) {
                Dinic.Ref ref = dinic.addEdge(e[0] + 2, e[1] + 2, infCap);
                compEdgeRefs[e[0]].add(new CompEdgeRef(ref, e[1]));
            }
            dinic.maxFlow(SS, TT);

            int[] cursor = new int[C];
            for (int s : sources) {
                if (dinic.edgeFlow(sourceRef[s], 1) == 0) continue;
                int cur = s;
                while (true) {
                    if (isSink[cur] && dinic.edgeFlow(sinkRef[cur], 1) > 0) {
                        dinic.consumeFlow(sinkRef[cur]);
                        pairs.add(new int[]{s, cur});
                        break;
                    }
                    boolean advanced = false;
                    while (cursor[cur] < compEdgeRefs[cur].size()) {
                        CompEdgeRef cer = compEdgeRefs[cur].get(cursor[cur]);
                        if (dinic.edgeFlow(cer.ref, infCap) > 0) {
                            dinic.consumeFlow(cer.ref);
                            cur = cer.to;
                            advanced = true;
                            break;
                        }
                        cursor[cur]++;
                    }
                    if (!advanced) break;
                }
            }
        }

        boolean[] matchedSource = new boolean[C];
        boolean[] matchedSink = new boolean[C];
        for (int[] pr : pairs) {
            matchedSource[pr[0]] = true;
            matchedSink[pr[1]] = true;
        }
        ArrayList<int[]> added = new ArrayList<>();
        int k = pairs.size();
        for (int i = 0; i < k; i++) {
            added.add(new int[]{pairs.get(i)[1], pairs.get((i + 1) % k)[0]});
        }
        ArrayList<Integer> unmatchedSources = new ArrayList<>();
        ArrayList<Integer> unmatchedSinks = new ArrayList<>();
        for (int s : sources) if (!matchedSource[s]) unmatchedSources.add(s);
        for (int t : sinks) if (!matchedSink[t]) unmatchedSinks.add(t);
        int a = unmatchedSources.size();
        int b = unmatchedSinks.size();
        if (a > 0 && b > 0) {
            for (int i = 0; i < Math.max(a, b); i++) {
                added.add(new int[]{unmatchedSinks.get(i % b), unmatchedSources.get((i + 1) % a)});
            }
        } else if (a > 0) {
            for (int s : unmatchedSources) added.add(new int[]{pairs.get(0)[1], s});
        } else if (b > 0) {
            for (int t : unmatchedSinks) added.add(new int[]{t, pairs.get(0)[0]});
        }

        StringBuilder sb = new StringBuilder();
        sb.append(added.size()).append('\n');
        for (int[] e : added) {
            sb.append(compRep[e[0]]).append(' ').append(compRep[e[1]]).append('\n');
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
