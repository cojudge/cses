## Approach

Use heavy-light decomposition. Root the tree, compute subtree sizes, and let each node's heavy child be its child with the largest subtree. Following heavy children splits the tree into chains, and numbering the nodes chain by chain makes every chain a contiguous range of positions. Any root-to-node path crosses only O(log n) chains, since each light edge at least halves the subtree size. Store the values by position in a segment tree with point assignment and range maximum. To answer a query, repeatedly lift whichever endpoint's chain head is deeper, taking the maximum over that chain segment, until both endpoints are in the same chain; then query the range between them. Use BFS instead of recursion, because the tree can be a path of length `2·10^5`.

## Complexity Analysis

- **Time Complexity:** O(n + q log² n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Segment tree over positions: point assignment, range maximum (iterative).
struct MaxSegmentTree {
    int size;
    vector<int> tree;
    explicit MaxSegmentTree(int n) : size(1) {
        while (size < n) size *= 2;
        tree.assign(2 * size, 0);
    }
    void build() {
        for (int i = size - 1; i >= 1; i--) tree[i] = max(tree[2 * i], tree[2 * i + 1]);
    }
    void assign(int pos, int value) {
        pos += size;
        tree[pos] = value;
        for (pos /= 2; pos >= 1; pos /= 2) tree[pos] = max(tree[2 * pos], tree[2 * pos + 1]);
    }
    int rangeMax(int l, int r) const {  // inclusive bounds
        int result = 0;
        for (l += size, r += size + 1; l < r; l /= 2, r /= 2) {
            if (l & 1) result = max(result, tree[l++]);
            if (r & 1) result = max(result, tree[--r]);
        }
        return result;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> value(n + 1);
    for (int v = 1; v <= n; v++) cin >> value[v];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // BFS from node 1 gives parents, depths and an order where parents come first.
    vector<int> parent(n + 1, 0), depth(n + 1, 0), order;
    order.reserve(n);
    order.push_back(1);
    for (size_t i = 0; i < order.size(); i++) {
        int v = order[i];
        for (int u : adj[v])
            if (u != parent[v]) {
                parent[u] = v;
                depth[u] = depth[v] + 1;
                order.push_back(u);
            }
    }

    // Subtree sizes and heavy children (processed in reverse BFS order).
    vector<int> subtreeSize(n + 1, 1), heavyChild(n + 1, 0);
    for (int i = n - 1; i > 0; i--) {
        int v = order[i], p = parent[v];
        subtreeSize[p] += subtreeSize[v];
    }
    for (int i = 1; i < n; i++) {
        int v = order[i], p = parent[v];
        if (heavyChild[p] == 0 || subtreeSize[v] > subtreeSize[heavyChild[p]]) heavyChild[p] = v;
    }

    // Number nodes chain by chain so that each heavy chain is contiguous.
    vector<int> chainHead(n + 1), position(n + 1);
    int nextPosition = 0;
    for (int v : order) {
        bool startsChain = (v == 1) || heavyChild[parent[v]] != v;
        if (!startsChain) continue;
        for (int u = v; u != 0; u = heavyChild[u]) {
            chainHead[u] = v;
            position[u] = nextPosition++;
        }
    }

    MaxSegmentTree segtree(n);
    for (int v = 1; v <= n; v++) segtree.tree[segtree.size + position[v]] = value[v];
    segtree.build();

    auto pathMax = [&](int a, int b) {
        int result = 0;
        while (chainHead[a] != chainHead[b]) {
            if (depth[chainHead[a]] < depth[chainHead[b]]) swap(a, b);
            result = max(result, segtree.rangeMax(position[chainHead[a]], position[a]));
            a = parent[chainHead[a]];
        }
        int lo = min(position[a], position[b]), hi = max(position[a], position[b]);
        return max(result, segtree.rangeMax(lo, hi));
    };

    string out;
    for (int i = 0; i < q; i++) {
        int type, a, b;
        cin >> type >> a >> b;
        if (type == 1) {
            segtree.assign(position[a], b);
        } else {
            out += to_string(pathMax(a, b));
            out += '\n';
        }
    }
    cout << out;
}
```
