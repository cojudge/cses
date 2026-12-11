## Approach

Say `L(x)` is the last position in the input of any value smaller than `x`. If `x` comes before `y`, `y` is larger than `x`, and `y` is pushed while `x` is still on its stack (`pos[y] < L(x)`), then `x` and `y` cannot share a stack: `y` would sit above `x` but must leave later. Every other pair may share a stack, so the task is to 2-color the graph of these forbidden pairs. Sweeping the input left to right, the forbidden partners of the current element are exactly the still-active earlier smaller elements; a parity disjoint-set union merges their components (one representative per component suffices), and a second sweep with a color-mask segment tree detects any edge joining equal colors, which is precisely the impossibility condition.

## Complexity Analysis

- **Time Complexity:** O(n log² n) for the sweep segment-tree operations and small-to-large component relabelling
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int INF_INT = 1000000000;

// Segment tree over values storing min/max DSU-root among active
// leaves; used to find active smaller neighbours in other components.
struct RootSegTree {
    int n;
    vector<int> mn, mx;
    RootSegTree(int n = 0) { init(n); }
    void init(int n_) {
        n = n_;
        mn.assign(4 * n + 4, INF_INT);
        mx.assign(4 * n + 4, -INF_INT);
    }
    void pointUpdate(int idx, int rootId) { update(1, 1, n, idx, rootId); }
    void update(int node, int l, int r, int idx, int rootId) {
        if (l == r) {
            mn[node] = rootId;
            mx[node] = (rootId >= INF_INT ? -INF_INT : rootId);
            return;
        }
        int mid = (l + r) / 2;
        if (idx <= mid) update(node * 2, l, mid, idx, rootId);
        else update(node * 2 + 1, mid + 1, r, idx, rootId);
        mn[node] = min(mn[node * 2], mn[node * 2 + 1]);
        mx[node] = max(mx[node * 2], mx[node * 2 + 1]);
    }
    int findFirst(int ql, int qr, int forbiddenRoot) {
        if (ql > qr) return -1;
        return findFirst(1, 1, n, ql, qr, forbiddenRoot);
    }
    int findFirst(int node, int l, int r, int ql, int qr, int forbiddenRoot) {
        if (r < ql || l > qr || mn[node] == INF_INT) return -1;
        if (mn[node] == mx[node] && mn[node] == forbiddenRoot) return -1;
        if (l == r) return l;
        int mid = (l + r) / 2;
        int left = findFirst(node * 2, l, mid, ql, qr, forbiddenRoot);
        if (left != -1) return left;
        return findFirst(node * 2 + 1, mid + 1, r, ql, qr, forbiddenRoot);
    }
};

// Segment tree over values storing OR of active colour masks.
struct MaskSegTree {
    int n;
    vector<int> tree;
    MaskSegTree(int n = 0) { init(n); }
    void init(int n_) {
        n = n_;
        tree.assign(4 * n + 4, 0);
    }
    void pointUpdate(int idx, int mask) { update(1, 1, n, idx, mask); }
    void update(int node, int l, int r, int idx, int mask) {
        if (l == r) {
            tree[node] = mask;
            return;
        }
        int mid = (l + r) / 2;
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
        int mid = (l + r) / 2;
        return query(node * 2, l, mid, ql, qr) | query(node * 2 + 1, mid + 1, r, ql, qr);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> perm(n), pos(n + 1);
    for (int i = 0; i < n; ++i) {
        cin >> perm[i];
        pos[perm[i]] = i;
    }

    // Lval[v] = last position of any value smaller than v (-1 for v=1).
    // Two elements x (earlier) and y (later, larger) cannot share a
    // stack when pos[y] < Lval[x]: y would be pushed before x pops.
    // All such pairs must get different stacks; everything else may
    // share. Sweeping left to right, the still-active earlier
    // elements with smaller values are exactly x's forbidden partners.
    vector<int> Lval(n + 1);
    int maxPos = -1;
    for (int v = 1; v <= n; ++v) {
        Lval[v] = maxPos;
        maxPos = max(maxPos, pos[v]);
    }
    vector<vector<int>> removals(n);
    for (int i = 0; i < n; ++i) {
        int v = perm[i];
        if (Lval[v] > i) removals[Lval[v]].push_back(v);
    }

    // Parity DSU (union by size, no path compression). Members of the
    // smaller component are relabelled in the root segment tree.
    vector<int> parent(n + 1), compSize(n + 1, 1), pw(n + 1, 0), curParity(n + 1, 0);
    vector<char> active(n + 1, 0);
    vector<vector<int>> members(n + 1);
    for (int v = 1; v <= n; ++v) {
        parent[v] = v;
        members[v] = {v};
    }
    RootSegTree rootSeg(n);

    auto findRoot = [&](int v) {
        int p = 0, u = v;
        while (parent[u] != u) {
            p ^= pw[u];
            u = parent[u];
        }
        return pair<int, int>(u, p);
    };

    function<void(int, int)> unionOpposite = [&](int x, int y) {
        auto fx = findRoot(x);
        auto fy = findRoot(y);
        int rx = fx.first, ry = fy.first;
        int delta = fx.second ^ fy.second ^ 1; // colour[rx] ^ colour[ry]
        if (compSize[rx] < compSize[ry]) {
            parent[rx] = ry;
            pw[rx] = delta;
            compSize[ry] += compSize[rx];
            for (int m : members[rx]) {
                if (active[m]) {
                    curParity[m] ^= delta;
                    rootSeg.pointUpdate(m, ry);
                }
                members[ry].push_back(m);
            }
            members[rx].clear();
        } else {
            parent[ry] = rx;
            pw[ry] = delta;
            compSize[rx] += compSize[ry];
            for (int m : members[ry]) {
                if (active[m]) {
                    curParity[m] ^= delta;
                    rootSeg.pointUpdate(m, rx);
                }
                members[rx].push_back(m);
            }
            members[ry].clear();
        }
    };

    for (int j = 0; j < n; ++j) {
        for (int v : removals[j]) {
            if (active[v]) {
                active[v] = 0;
                rootSeg.pointUpdate(v, INF_INT);
            }
        }
        int v = perm[j];
        while (true) {
            int rootV = findRoot(v).first;
            int leaf = rootSeg.findFirst(1, v - 1, rootV);
            if (leaf == -1) break;
            unionOpposite(v, leaf);
        }
        if (Lval[v] > j) {
            active[v] = 1;
            auto fr = findRoot(v);
            curParity[v] = fr.second;
            rootSeg.pointUpdate(v, fr.first);
        }
    }

    vector<int> colorVal(n + 1);
    for (int v = 1; v <= n; ++v) colorVal[v] = findRoot(v).second;

    // Validation sweep: no active smaller neighbour may share v's colour.
    MaskSegTree maskSeg(n);
    bool impossible = false;
    for (int j = 0; j < n && !impossible; ++j) {
        for (int v : removals[j]) maskSeg.pointUpdate(v, 0);
        int v = perm[j];
        int mask = maskSeg.rangeOr(1, v - 1);
        if (mask & (1 << colorVal[v])) impossible = true;
        else if (Lval[v] > j) maskSeg.pointUpdate(v, 1 << colorVal[v]);
    }

    if (impossible) {
        cout << "IMPOSSIBLE\n";
        return 0;
    }
    for (int j = 0; j < n; ++j) {
        if (j) cout << ' ';
        cout << colorVal[perm[j]] + 1;
    }
    cout << '\n';
    return 0;
}
```
