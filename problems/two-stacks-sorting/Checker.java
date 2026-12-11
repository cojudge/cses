import java.io.*;
import java.nio.file.*;
import java.util.*;

/** Checker: Two Stacks Sorting. Exit 0 = accepted. */
public class Main {
    static final class Tokens {
        private final String[] t;
        private int i = 0;
        Tokens(String file) throws IOException {
            String s = new String(Files.readAllBytes(Paths.get(file)));
            String trimmed = s.trim();
            t = trimmed.isEmpty() ? new String[0] : trimmed.split("\\s+");
        }
        boolean hasNext() { return i < t.length; }
        String next() {
            if (i >= t.length) throw new Reject("output ended too early");
            return t[i++];
        }
        long nextLong() {
            String s = next();
            try { return Long.parseLong(s); } catch (NumberFormatException e) { throw new Reject("expected an integer, got '" + abbrev(s) + "'"); }
        }
        int nextInt() { return (int) nextLong(); }
        void expectEnd() { if (hasNext()) throw new Reject("extra output after the answer: '" + abbrev(t[i]) + "'"); }
    }

    static final class Reject extends RuntimeException {
        Reject(String m) { super(m); }
    }

    static String abbrev(String s) { return s.length() > 40 ? s.substring(0, 40) + "..." : s; }

    static final int INF_INT = 1_000_000_000;

    static final class RootSegTree {
        final int n;
        final int[] mn, mx;
        RootSegTree(int n) {
            this.n = n;
            mn = new int[4 * n + 4];
            mx = new int[4 * n + 4];
            build(1, 1, n);
        }
        void build(int node, int l, int r) {
            mn[node] = INF_INT;
            mx[node] = -INF_INT;
            if (l == r) return;
            int mid = (l + r) >>> 1;
            build(node * 2, l, mid);
            build(node * 2 + 1, mid + 1, r);
        }
        void pointUpdate(int idx, int rootId) { update(1, 1, n, idx, rootId); }
        void update(int node, int l, int r, int idx, int rootId) {
            if (l == r) {
                mn[node] = rootId;
                mx[node] = (rootId >= INF_INT ? -INF_INT : rootId);
                return;
            }
            int mid = (l + r) >>> 1;
            if (idx <= mid) update(node * 2, l, mid, idx, rootId);
            else update(node * 2 + 1, mid + 1, r, idx, rootId);
            mn[node] = Math.min(mn[node * 2], mn[node * 2 + 1]);
            mx[node] = Math.max(mx[node * 2], mx[node * 2 + 1]);
        }
        int findFirst(int ql, int qr, int forbiddenRoot) {
            if (ql > qr) return -1;
            return findFirst(1, 1, n, ql, qr, forbiddenRoot);
        }
        int findFirst(int node, int l, int r, int ql, int qr, int forbiddenRoot) {
            if (r < ql || l > qr || mn[node] == INF_INT) return -1;
            if (mn[node] == mx[node] && mn[node] == forbiddenRoot) return -1;
            if (l == r) return l;
            int mid = (l + r) >>> 1;
            int left = findFirst(node * 2, l, mid, ql, qr, forbiddenRoot);
            if (left != -1) return left;
            return findFirst(node * 2 + 1, mid + 1, r, ql, qr, forbiddenRoot);
        }
    }

    static final class MaskSegTree {
        final int n;
        final int[] tree;
        MaskSegTree(int n) {
            this.n = n;
            tree = new int[4 * n + 4];
        }
        void pointUpdate(int idx, int mask) { update(1, 1, n, idx, mask); }
        void update(int node, int l, int r, int idx, int mask) {
            if (l == r) {
                tree[node] = mask;
                return;
            }
            int mid = (l + r) >>> 1;
            if (idx <= mid) update(node * 2, l, mid, idx, mask);
            else update(node * 2 + 1, mid + 1, r, idx, mask);
            tree[node] = tree[node * 2] | tree[node * 2 + 1];
        }
        int rangeOr(int ql, int qr) {
            if (ql > qr) return 0;
            return query(1, 1, n, ql, qr);
        }
        int query(int node, int l, int r, int ql, int qr) {
            if (r < ql || l > qr) return 0;
            if (ql <= l && r <= qr) return tree[node];
            int mid = (l + r) >>> 1;
            return query(node * 2, l, mid, ql, qr) | query(node * 2 + 1, mid + 1, r, ql, qr);
        }
    }

    // Reference solvability check (same algorithm as the solution):
    // returns true iff a valid stack assignment exists.
    static boolean solvable(int[] perm) {
        int n = perm.length;
        int[] pos = new int[n + 1];
        for (int i = 0; i < n; i++) pos[perm[i]] = i;
        int[] Lval = new int[n + 1];
        int maxPos = -1;
        for (int v = 1; v <= n; v++) {
            Lval[v] = maxPos;
            if (pos[v] > maxPos) maxPos = pos[v];
        }
        @SuppressWarnings("unchecked")
        List<Integer>[] removals = new List[n];
        for (int i = 0; i < n; i++) removals[i] = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            int v = perm[i];
            if (Lval[v] > i) removals[Lval[v]].add(v);
        }
        int[] parent = new int[n + 1];
        int[] compSize = new int[n + 1];
        int[] pw = new int[n + 1];
        boolean[] active = new boolean[n + 1];
        @SuppressWarnings("unchecked")
        List<Integer>[] members = new List[n + 1];
        for (int v = 1; v <= n; v++) {
            parent[v] = v;
            compSize[v] = 1;
            members[v] = new ArrayList<>();
            members[v].add(v);
        }
        RootSegTree rootSeg = new RootSegTree(n);
        // Local DSU helpers via arrays and loops (no path compression).
        for (int j = 0; j < n; j++) {
            for (int v : removals[j]) {
                if (active[v]) {
                    active[v] = false;
                    rootSeg.pointUpdate(v, INF_INT);
                }
            }
            int v = perm[j];
            while (true) {
                int rootV = v, pv = 0;
                int u = v;
                while (parent[u] != u) {
                    pv ^= pw[u];
                    u = parent[u];
                }
                rootV = u;
                int leaf = rootSeg.findFirst(1, v - 1, rootV);
                if (leaf == -1) break;
                // union(v, leaf) with opposite colors
                int rx = rootV, px = pv;
                int ry = leaf, py = 0;
                u = leaf;
                while (parent[u] != u) {
                    py ^= pw[u];
                    u = parent[u];
                }
                ry = u;
                int delta = px ^ py ^ 1;
                if (compSize[rx] < compSize[ry]) {
                    parent[rx] = ry;
                    pw[rx] = delta;
                    compSize[ry] += compSize[rx];
                    for (int m : members[rx]) {
                        if (active[m]) rootSeg.pointUpdate(m, ry);
                        members[ry].add(m);
                    }
                    members[rx] = null;
                } else {
                    parent[ry] = rx;
                    pw[ry] = delta;
                    compSize[rx] += compSize[ry];
                    for (int m : members[ry]) {
                        if (active[m]) rootSeg.pointUpdate(m, rx);
                        members[rx].add(m);
                    }
                    members[ry] = null;
                }
            }
            if (Lval[v] > j) {
                active[v] = true;
                int u = v;
                while (parent[u] != u) u = parent[u];
                rootSeg.pointUpdate(v, u);
            }
        }
        int[] colorVal = new int[n + 1];
        for (int v = 1; v <= n; v++) {
            int p = 0, u = v;
            while (parent[u] != u) {
                p ^= pw[u];
                u = parent[u];
            }
            colorVal[v] = p;
        }
        MaskSegTree maskSeg = new MaskSegTree(n);
        for (int j = 0; j < n; j++) {
            for (int v : removals[j]) maskSeg.pointUpdate(v, 0);
            int v = perm[j];
            int mask = maskSeg.rangeOr(1, v - 1);
            if ((mask & (1 << colorVal[v])) != 0) return false;
            if (Lval[v] > j) maskSeg.pointUpdate(v, 1 << colorVal[v]);
        }
        return true;
    }

    public static void main(String[] args) throws IOException {
        Tokens in = new Tokens("input.txt"), out = new Tokens("output.txt"), ans = new Tokens("answer.txt");
        try {
            check(in, out, ans);
        } catch (Reject r) {
            System.out.println("Wrong answer: " + r.getMessage());
            System.exit(1);
        }
        System.out.println("ok");
    }

    static void check(Tokens in, Tokens out, Tokens ans) {
        int n = in.nextInt();
        int[] perm = new int[n];
        for (int i = 0; i < n; i++) perm[i] = in.nextInt();

        String first = out.next();
        boolean possible = solvable(perm);
        if (first.equalsIgnoreCase("IMPOSSIBLE")) {
            if (possible) throw new Reject("a valid assignment exists, but IMPOSSIBLE was printed");
            out.expectEnd();
            return;
        }
        if (!possible) throw new Reject("no valid assignment exists, but stack numbers were printed");

        int[] assign = new int[n];
        assign[0] = parseStack(first);
        for (int i = 1; i < n; i++) assign[i] = parseStack(out.next());
        out.expectEnd();

        // Simulate: forced pops, pushes per the assignment.
        ArrayDeque<Integer> s1 = new ArrayDeque<>();
        ArrayDeque<Integer> s2 = new ArrayDeque<>();
        int idx = 0;
        int need = 1;
        while (need <= n) {
            boolean popped = false;
            if (!s1.isEmpty() && s1.peek() == need) {
                s1.pop();
                need++;
                popped = true;
            } else if (!s2.isEmpty() && s2.peek() == need) {
                s2.pop();
                need++;
                popped = true;
            }
            if (popped) continue;
            if (idx >= n) {
                throw new Reject("simulation stuck: element " + need + " cannot be output");
            }
            if (assign[idx] == 1) s1.push(perm[idx]);
            else s2.push(perm[idx]);
            idx++;
        }
        if (idx < n) throw new Reject("not all input elements were pushed");
    }

    static int parseStack(String tok) {
        if (tok.equals("1")) return 1;
        if (tok.equals("2")) return 2;
        throw new Reject("stack number must be 1 or 2, got '" + abbrev(tok) + "'");
    }
}
