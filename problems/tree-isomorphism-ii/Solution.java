import java.io.*;
import java.util.*;

/** Reference solution: Tree Isomorphism II (CSES 1701). Centers + AHU encoding. */
public class Main {
    static final class AHU {
        final Map<String, Integer> sigMap = new HashMap<>();
        int nextId = 0;

        int signatureId(String key) {
            Integer existing = sigMap.get(key);
            if (existing != null) return existing;
            int id = nextId++;
            sigMap.put(key, id);
            return id;
        }

        // {code, height} of the tree rooted at root, not crossing the
        // forbidden edge root-blocked (blocked = -1 means unrestricted).
        int[] rootedCode(List<Integer>[] adj, int n, int root, int blocked) {
            int[] parent = new int[n + 1];
            int[] order = new int[n];
            int ordCnt = 0;
            int[] stack = new int[n];
            int sp = 0;
            parent[root] = -1;
            stack[sp++] = root;
            while (sp > 0) {
                int u = stack[--sp];
                order[ordCnt++] = u;
                for (int v : adj[u]) {
                    if (v == parent[u] || (u == root && v == blocked)) continue;
                    parent[v] = u;
                    stack[sp++] = v;
                }
            }
            @SuppressWarnings("unchecked")
            ArrayList<Integer>[] childCodes = new ArrayList[n + 1];
            for (int i = 1; i <= n; i++) childCodes[i] = new ArrayList<>();
            int[] height = new int[n + 1];
            int[] nodeCode = new int[n + 1];
            for (int idx = ordCnt - 1; idx >= 0; idx--) {
                int u = order[idx];
                ArrayList<Integer> codes = childCodes[u];
                Collections.sort(codes);
                StringBuilder sig = new StringBuilder();
                sig.append(height[u]);
                for (int c : codes) sig.append(',').append(c);
                int id = signatureId(sig.toString());
                nodeCode[u] = id;
                int p = parent[u];
                if (p > 0) {
                    childCodes[p].add(id);
                    if (height[u] + 1 > height[p]) height[p] = height[u] + 1;
                }
            }
            return new int[]{nodeCode[root], height[root]};
        }

        static int[] findCenters(List<Integer>[] adj, int n) {
            if (n == 2) return new int[]{1, 2};
            int[] deg = new int[n + 1];
            for (int i = 1; i <= n; i++) deg[i] = adj[i].size();
            boolean[] removed = new boolean[n + 1];
            int[] queue = new int[n];
            int qh = 0, qt = 0;
            for (int i = 1; i <= n; i++) {
                if (deg[i] == 1) queue[qt++] = i;
            }
            int remaining = n;
            while (remaining > 2) {
                int layerSize = qt - qh;
                remaining -= layerSize;
                for (int i = 0; i < layerSize; i++) {
                    int u = queue[qh++];
                    removed[u] = true;
                    for (int v : adj[u]) {
                        if (!removed[v] && --deg[v] == 1) queue[qt++] = v;
                    }
                }
            }
            int cnt = 0;
            for (int i = 1; i <= n; i++) if (!removed[i]) cnt++;
            int[] centers = new int[cnt];
            int ci = 0;
            for (int i = 1; i <= n; i++) {
                if (!removed[i]) centers[ci++] = i;
            }
            return centers;
        }

        int rootedTreeCode(List<Integer>[] adj, int n) {
            int[] centers = findCenters(adj, n);
            if (centers.length == 1) {
                return rootedCode(adj, n, centers[0], -1)[0];
            }
            int c1 = centers[0], c2 = centers[1];
            int[] r1 = rootedCode(adj, n, c1, c2);
            int[] r2 = rootedCode(adj, n, c2, c1);
            int lo = Math.min(r1[0], r2[0]);
            int hi = Math.max(r1[0], r2[0]);
            String key = (1 + Math.max(r1[1], r2[1])) + "," + lo + "," + hi;
            return signatureId(key);
        }
    }

    public static void main(String[] args) throws IOException {
        FastIn in = new FastIn();
        int t = in.nextInt();
        StringBuilder sb = new StringBuilder();
        for (int tc = 0; tc < t; tc++) {
            int n = in.nextInt();
            List<Integer>[] adj1 = new ArrayList[n + 1];
            List<Integer>[] adj2 = new ArrayList[n + 1];
            for (int i = 1; i <= n; i++) {
                adj1[i] = new ArrayList<>();
                adj2[i] = new ArrayList<>();
            }
            for (int i = 0; i < n - 1; i++) {
                int a = in.nextInt(), b = in.nextInt();
                adj1[a].add(b);
                adj1[b].add(a);
            }
            for (int i = 0; i < n - 1; i++) {
                int a = in.nextInt(), b = in.nextInt();
                adj2[a].add(b);
                adj2[b].add(a);
            }
            AHU ahu = new AHU();
            int code1 = ahu.rootedTreeCode(adj1, n);
            int code2 = ahu.rootedTreeCode(adj2, n);
            sb.append(code1 == code2 ? "YES\n" : "NO\n");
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
