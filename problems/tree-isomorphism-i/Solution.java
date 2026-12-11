import java.io.*;
import java.util.*;

/** Reference solution: Tree Isomorphism I (CSES 1700). Rooted AHU encoding. */
public class Main {
    static Map<String, Integer> sigMap;
    static int nextId;

    // Canonical rooted-tree code for the tree given by adjacency adj,
    // rooted at node 1. Codes are assigned bottom-up from signatures
    // (height + sorted child codes) in a dictionary shared by both trees.
    static int rootCode(List<Integer>[] adj, int n) {
        int[] parent = new int[n + 1];
        int[] order = new int[n];
        int[] stack = new int[n];
        int sp = 0, ordCnt = 0;
        parent[1] = -1;
        stack[sp++] = 1;
        while (sp > 0) {
            int u = stack[--sp];
            order[ordCnt++] = u;
            for (int v : adj[u]) {
                if (v != parent[u]) {
                    parent[v] = u;
                    stack[sp++] = v;
                }
            }
        }

        @SuppressWarnings("unchecked")
        ArrayList<Integer>[] childCodes = new ArrayList[n + 1];
        for (int i = 1; i <= n; i++) childCodes[i] = new ArrayList<>();
        int[] height = new int[n + 1];
        int[] nodeCode = new int[n + 1];
        for (int idx = n - 1; idx >= 0; idx--) {
            int u = order[idx];
            ArrayList<Integer> codes = childCodes[u];
            Collections.sort(codes);
            StringBuilder sig = new StringBuilder();
            sig.append(height[u]);
            for (int c : codes) sig.append(',').append(c);
            String key = sig.toString();
            Integer existing = sigMap.get(key);
            int id;
            if (existing == null) {
                id = nextId++;
                sigMap.put(key, id);
            } else {
                id = existing;
            }
            nodeCode[u] = id;
            int p = parent[u];
            if (p > 0) {
                childCodes[p].add(id);
                if (height[u] + 1 > height[p]) height[p] = height[u] + 1;
            }
        }
        return nodeCode[1];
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
            sigMap = new HashMap<>();
            nextId = 0;
            int code1 = rootCode(adj1, n);
            int code2 = rootCode(adj2, n);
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
