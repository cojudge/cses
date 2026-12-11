## Approach

For unrooted trees, first find the center(s) by repeatedly stripping leaves level by level; isomorphic trees have the same center structure (one center, or two joined by an edge). Root each tree at its center — for a bicentral tree, cut the central edge and join the two rooted sides under a virtual root — and compute AHU codes bottom-up: a node's signature is its height followed by the sorted codes of its children, mapped through a dictionary shared by the two trees. The roots (or virtual roots) receive the same code exactly when the unrooted trees are isomorphic.

## Complexity Analysis

- **Time Complexity:** O(n log n) per test case (sorting child codes)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// AHU canonical codes for rooted unordered trees: a node's signature is
// its height followed by the sorted codes of its children, mapped to a
// small integer through a dictionary shared between the two trees.
struct AHU {
    map<vector<int>, int> sigMap;
    int nextId = 0;
    vector<int> parent_, order_, height_, nodeCode_;
    vector<vector<int>> childCodes_;

    int signatureId(const vector<int>& sig) {
        auto it = sigMap.find(sig);
        if (it != sigMap.end()) return it->second;
        int id = nextId++;
        sigMap.emplace(sig, id);
        return id;
    }

    // Code and height of the tree rooted at `root`, not crossing the
    // forbidden edge root-blocked (blocked = -1 means no restriction).
    pair<int, int> rootedCode(const vector<vector<int>>& adj, int n, int root, int blocked) {
        int N = n;
        parent_.assign(N + 1, 0);
        order_.clear();
        vector<int> stack = {root};
        parent_[root] = -1;
        while (!stack.empty()) {
            int u = stack.back();
            stack.pop_back();
            order_.push_back(u);
            for (int v : adj[u]) {
                if (v == parent_[u] || (u == root && v == blocked)) continue;
                parent_[v] = u;
                stack.push_back(v);
            }
        }
        childCodes_.assign(N + 1, {});
        height_.assign(N + 1, 0);
        nodeCode_.assign(N + 1, 0);
        for (int idx = (int)order_.size() - 1; idx >= 0; idx--) {
            int u = order_[idx];
            auto& codes = childCodes_[u];
            sort(codes.begin(), codes.end());
            vector<int> sig;
            sig.reserve(codes.size() + 1);
            sig.push_back(height_[u]);
            sig.insert(sig.end(), codes.begin(), codes.end());
            int id = signatureId(sig);
            nodeCode_[u] = id;
            int p = parent_[u];
            if (p > 0) {
                childCodes_[p].push_back(id);
                height_[p] = max(height_[p], height_[u] + 1);
            }
        }
        return {nodeCode_[root], height_[root]};
    }

    static vector<int> findCenters(const vector<vector<int>>& adj, int n) {
        vector<int> deg(n + 1);
        for (int i = 1; i <= n; i++) deg[i] = (int)adj[i].size();
        vector<char> removed(n + 1, 0);
        vector<int> queue;
        for (int i = 1; i <= n; i++) {
            if (deg[i] == 1) queue.push_back(i);
        }
        if (n == 2) return {1, 2};
        int remaining = n;
        size_t qh = 0;
        while (remaining > 2) {
            size_t layerSize = queue.size() - qh;
            remaining -= (int)layerSize;
            for (size_t i = 0; i < layerSize; i++) {
                int u = queue[qh++];
                removed[u] = 1;
                for (int v : adj[u]) {
                    if (!removed[v] && --deg[v] == 1) queue.push_back(v);
                }
            }
        }
        vector<int> centers;
        for (int i = 1; i <= n; i++) {
            if (!removed[i]) centers.push_back(i);
        }
        return centers;
    }

    int rootedTreeCode(const vector<vector<int>>& adj, int n) {
        vector<int> centers = findCenters(adj, n);
        if (centers.size() == 1) {
            return rootedCode(adj, n, centers[0], -1).first;
        }
        int c1 = centers[0], c2 = centers[1];
        auto [code1, h1] = rootedCode(adj, n, c1, c2);
        auto [code2, h2] = rootedCode(adj, n, c2, c1);
        int lo = min(code1, code2), hi = max(code1, code2);
        vector<int> sig = {1 + max(h1, h2), lo, hi};
        return signatureId(sig);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    if (!(cin >> t)) return 0;
    while (t--) {
        int n;
        cin >> n;
        vector<vector<int>> adj1(n + 1), adj2(n + 1);
        for (int i = 0; i < n - 1; i++) {
            int a, b;
            cin >> a >> b;
            adj1[a].push_back(b);
            adj1[b].push_back(a);
        }
        for (int i = 0; i < n - 1; i++) {
            int a, b;
            cin >> a >> b;
            adj2[a].push_back(b);
            adj2[b].push_back(a);
        }
        AHU ahu;
        int code1 = ahu.rootedTreeCode(adj1, n);
        int code2 = ahu.rootedTreeCode(adj2, n);
        cout << (code1 == code2 ? "YES\n" : "NO\n");
    }
}
```
