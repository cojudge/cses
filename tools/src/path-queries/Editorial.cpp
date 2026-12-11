#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<long long> bit;
    explicit Fenwick(int n) : n(n), bit(n + 1, 0) {}
    void add(int idx, long long delta) {  // 0-based position
        for (int i = idx + 1; i <= n; i += i & -i) bit[i] += delta;
    }
    long long prefixSum(int idx) const {  // sum of positions 0..idx
        long long s = 0;
        for (int i = idx + 1; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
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

    // Range-add, point-query Fenwick tree: adding value[s] to the whole
    // subtree range of s means a point query at t gives the sum of values
    // on the root-to-t path.
    Fenwick bit(n);
    auto rangeAdd = [&](int node, long long delta) {
        int l = tin[node], r = tin[node] + size[node] - 1;
        bit.add(l, delta);
        if (r + 1 < n) bit.add(r + 1, -delta);
    };
    for (int i = 1; i <= n; i++) rangeAdd(i, value[i]);

    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int s;
            long long x;
            cin >> s >> x;
            rangeAdd(s, x - value[s]);
            value[s] = x;
        } else {
            int s;
            cin >> s;
            cout << bit.prefixSum(tin[s]) << '\n';
        }
    }
}
