import java.io.*;
import java.util.ArrayList;
import java.util.List;

/**
 * Reference solution: Two Stacks Sorting (CSES 2402).
 *
 * Two elements x (earlier in the input) and y (later, larger value)
 * cannot share a stack if y is pushed before x pops, i.e. before the
 * last element smaller than x has been popped. Writing L(x) for the
 * last position of any value smaller than x, such pairs (x, y) with
 * pos[x] < pos[y] < L(x) and y > x must go to different stacks. All
 * other pairs may share a stack. The task is therefore a graph
 * bipartition problem; a sweep with a parity DSU (union-find) over
 * the still-active earlier elements computes a 2-coloring, and a
 * second sweep verifies that no edge joins equal colors (which is
 * exactly the impossibility condition).
 */
public class Main {
    static final int INF_INT = 1_000_000_000;

    // Segment tree over values storing min/max DSU-root among active
    // leaves, used to find active smaller neighbors in other
    // components during the sweep.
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
                if (rootId >= INF_INT) mn[node] = INF_INT;
                return;
            }
            int mid = (l + r) >>> 1;
            if (idx <= mid) update(node * 2, l, mid, idx, rootId);
            else update(node * 2 + 1, mid + 1, r, idx, rootId);
            mn[node] = Math.min(mn[node * 2], mn[node * 2 + 1]);
            mx[node] = Math.max(mx[node * 2], mx[node * 2 + 1]);
        }
        // First active value in [ql, qr] whose root != forbiddenRoot, or -1.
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

    // Segment tree over values storing OR of active color masks.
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

    static int[] parent, compSize, pw;
    static int[] curParity;      // parity to current root, valid while active
    static boolean[] active;
    static List<Integer>[] members;
    static RootSegTree rootSeg;

    // Returns {root, parityToRoot}; no path compression (union by size).
    static int[] findRoot(int v) {
        int p = 0, u = v;
        while (parent[u] != u) {
            p ^= pw[u];
            u = parent[u];
        }
        return new int[] {u, p};
    }

    // Union with requirement color[x] ^ color[y] = 1. Returns false on
    // parity conflict (does not occur for the calls made by the sweep,
    // which always merge distinct components).
    static boolean unionOpposite(int x, int y) {
        int[] fx = findRoot(x);
        int[] fy = findRoot(y);
        int rx = fx[0], ry = fy[0];
        int px = fx[1], py = fy[1];
        if (rx == ry) return (px ^ py) == 1;
        int delta = px ^ py ^ 1; // color[rx] ^ color[ry]
        if (compSize[rx] < compSize[ry]) {
            parent[rx] = ry;
            pw[rx] = delta;
            compSize[ry] += compSize[rx];
            for (int m : members[rx]) {
                if (active[m]) {
                    curParity[m] ^= delta;
                    rootSeg.pointUpdate(m, ry);
                }
                members[ry].add(m);
            }
            members[rx] = null;
        } else {
            parent[ry] = rx;
            pw[ry] = delta;
            compSize[rx] += compSize[ry];
            for (int m : members[ry]) {
                if (active[m]) {
                    curParity[m] ^= delta;
                    rootSeg.pointUpdate(m, rx);
                }
                members[rx].add(m);
            }
            members[ry] = null;
        }
        return true;
    }

    public static void main(String[] args) throws IOException {
        DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
        int n = nextInt(in);
        int[] perm = new int[n];
        int[] pos = new int[n + 1];
        for (int i = 0; i < n; i++) {
            perm[i] = nextInt(in);
            pos[perm[i]] = i;
        }
        // Lval[v] = last position of any value smaller than v (-1 for v=1).
        int[] Lval = new int[n + 1];
        int maxPos = -1;
        for (int v = 1; v <= n; v++) {
            Lval[v] = maxPos;
            if (pos[v] > maxPos) maxPos = pos[v];
        }
        // Removals at step j: values whose Lval == j.
        @SuppressWarnings("unchecked")
        List<Integer>[] removals = new List[n];
        for (int i = 0; i < n; i++) removals[i] = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            int v = perm[i];
            if (Lval[v] > i) removals[Lval[v]].add(v);
        }

        parent = new int[n + 1];
        compSize = new int[n + 1];
        pw = new int[n + 1];
        curParity = new int[n + 1];
        active = new boolean[n + 1];
        @SuppressWarnings("unchecked")
        List<Integer>[] mem = new List[n + 1];
        for (int v = 1; v <= n; v++) {
            parent[v] = v;
            compSize[v] = 1;
            mem[v] = new ArrayList<>();
            mem[v].add(v);
        }
        members = mem;
        rootSeg = new RootSegTree(n);

        for (int j = 0; j < n; j++) {
            for (int v : removals[j]) {
                if (active[v]) {
                    active[v] = false;
                    rootSeg.pointUpdate(v, INF_INT);
                }
            }
            int v = perm[j];
            // Union v with active smaller neighbors from other components.
            while (true) {
                int rootV = findRoot(v)[0];
                int leaf = rootSeg.findFirst(1, v - 1, rootV);
                if (leaf == -1) break;
                unionOpposite(v, leaf);
            }
            if (Lval[v] > j) {
                active[v] = true;
                int[] fr = findRoot(v);
                curParity[v] = fr[1];
                rootSeg.pointUpdate(v, fr[0]);
            }
        }

        int[] colorVal = new int[n + 1];
        for (int v = 1; v <= n; v++) colorVal[v] = findRoot(v)[1]; // root color 0

        // Validation sweep: no active smaller neighbor may share v's color.
        MaskSegTree maskSeg = new MaskSegTree(n);
        boolean impossible = false;
        for (int j = 0; j < n && !impossible; j++) {
            for (int v : removals[j]) maskSeg.pointUpdate(v, 0);
            int v = perm[j];
            int mask = maskSeg.rangeOr(1, v - 1);
            if ((mask & (1 << colorVal[v])) != 0) impossible = true;
            else if (Lval[v] > j) maskSeg.pointUpdate(v, 1 << colorVal[v]);
        }

        if (impossible) {
            System.out.println("IMPOSSIBLE");
            return;
        }
        StringBuilder out = new StringBuilder();
        for (int j = 0; j < n; j++) {
            if (j > 0) out.append(' ');
            out.append(colorVal[perm[j]] + 1);
        }
        System.out.println(out);
    }

    static int nextInt(DataInputStream in) throws IOException {
        int r = 0, b = in.read();
        while (b < '0' || b > '9') {
            if (b < 0) return r;
            b = in.read();
        }
        while (b >= '0' && b <= '9') { r = r * 10 + (b - '0'); b = in.read(); }
        return r;
    }
}
