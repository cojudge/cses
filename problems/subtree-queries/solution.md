## Approach

Flatten the rooted tree with an iterative depth-first order: the nodes of every subtree then form one contiguous range of positions. A Fenwick tree over this order stores the node values, so changing a node's value is a point update at its position and a subtree sum is a range sum. Subtree sizes, needed to turn a position into a whole subtree range, come from a bottom-up pass over the same order. Sums can exceed 32 bits (up to 2·10^14), so 64-bit integers are used throughout.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<long long> bit;
    explicit Fenwick(int n) : n(n), bit(n + 1, 0) {}
    void add(int idx, long long delta) {  // 0-based position
        for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
    }
    long long sumPrefix(int idx) const {  // sum of positions 0..idx (idx may be -1)
        long long s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
    long long rangeSum(int l, int r) const { return sumPrefix(r) - sumPrefix(l - 1); }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    if (!(cin >> n >> q)) return 0;
    vector<long long> value(n + 1);
    for (int i = 1; i <= n; i++) cin >> value[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // Iterative depth-first order from the root (a chain-shaped tree would
    // overflow a recursive search). In this order the subtree of u is the
    // contiguous range tin[u] .. tin[u] + size[u] - 1.
    vector<int> parent(n + 1, 0), order;
    order.reserve(n);
    parent[1] = -1;
    vector<int> stack = {1};
    while (!stack.empty()) {
        int u = stack.back();
        stack.pop_back();
        order.push_back(u);
        for (int v : adj[u]) {
            if (v != parent[u]) {
                parent[v] = u;
                stack.push_back(v);
            }
        }
    }
    vector<int> tin(n + 1), size(n + 1, 1);
    for (int i = 0; i < n; i++) tin[order[i]] = i;
    for (int i = n - 1; i >= 0; i--) {
        int u = order[i];
        if (parent[u] > 0) size[parent[u]] += size[u];
    }

    Fenwick bit(n);
    for (int i = 1; i <= n; i++) bit.add(tin[i], value[i]);

    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int s;
            long long x;
            cin >> s >> x;
            bit.add(tin[s], x - value[s]);
            value[s] = x;
        } else {
            int s;
            cin >> s;
            int l = tin[s], r = tin[s] + size[s] - 1;
            cout << bit.rangeSum(l, r) << '\n';
        }
    }
}
```
