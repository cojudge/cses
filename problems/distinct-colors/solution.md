## Approach

Flatten the rooted tree with an iterative depth-first order: the nodes of every subtree then form one contiguous range of positions. Answer each subtree range offline, ordered by its right end. Sweeping the flattened order from left to right, a Fenwick tree keeps a marker only at the most recent occurrence of each color seen so far (the previous occurrence of the same color is unmarked); the markers inside a range are therefore exactly its distinct colors. Colors up to 10^9 are compressed before indexing the last-occurrence table.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<int> bit;
    explicit Fenwick(int n) : n(n), bit(n + 1, 0) {}
    void add(int idx, int delta) {  // 0-based position
        for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
    }
    int prefixSum(int idx) const {  // sum of positions 0..idx (idx may be -1)
        int s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<int> color(n + 1);
    for (int i = 1; i <= n; i++) cin >> color[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // Compress the colors to 0..n-1 for indexing the last-occurrence array.
    vector<int> values(color.begin() + 1, color.end());
    sort(values.begin(), values.end());
    values.erase(unique(values.begin(), values.end()), values.end());
    vector<int> comp(n + 1);
    for (int i = 1; i <= n; i++) {
        comp[i] = lower_bound(values.begin(), values.end(), color[i]) - values.begin();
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

    // Answer every subtree range offline, ordered by its right end.
    // Sweeping the flattened order left to right, the Fenwick tree holds a
    // marker (1) only at the most recent occurrence of each color seen so
    // far, so the markers inside [l, r] are exactly the distinct colors
    // in that range.
    struct Query {
        int l, r, node;
    };
    vector<Query> queries;
    queries.reserve(n);
    for (int i = 1; i <= n; i++) {
        queries.push_back({tin[i], tin[i] + size[i] - 1, i});
    }
    sort(queries.begin(), queries.end(),
         [](const Query& a, const Query& b) { return a.r < b.r; });

    vector<int> answer(n + 1, 0);
    vector<int> last(values.size(), -1);
    Fenwick bit(n);
    int swept = 0;  // positions [0, swept) have been inserted
    for (const Query& qu : queries) {
        while (swept <= qu.r) {
            int node = order[swept];
            int c = comp[node];
            if (last[c] != -1) bit.add(last[c], -1);
            bit.add(swept, 1);
            last[c] = swept;
            swept++;
        }
        answer[qu.node] = bit.prefixSum(qu.r) - bit.prefixSum(qu.l - 1);
    }

    for (int i = 1; i <= n; i++) {
        if (i > 1) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
}
```
