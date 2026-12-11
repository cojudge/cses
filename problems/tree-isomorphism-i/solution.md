## Approach

Root both trees at node 1 and compute canonical AHU codes bottom-up: a leaf's signature is its height (0) alone, and an internal node's signature is its height followed by the sorted codes of its children, mapped to a small integer through a dictionary shared by the two trees of a test case. Identical rooted subtree shapes always receive identical codes, and different shapes receive different codes (the height component separates shapes of different heights), so the roots' codes agree exactly when the rooted unordered trees are isomorphic. Children are attached by an iterative stack traversal from the root, processing nodes in reverse order so every child is coded before its parent.

## Complexity Analysis

- **Time Complexity:** O(n log n) per test case (sorting child codes)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Canonical code of a rooted tree (root at node 1) under AHU encoding:
// each node's signature is its height followed by the sorted codes of
// its children, mapped to a small integer through a dictionary shared
// between the two trees of a test case. Identical signatures get
// identical codes, so the roots' codes match iff the trees are
// isomorphic as rooted unordered trees.
int rootCode(const vector<vector<int>>& adj, int n,
             map<vector<int>, int>& sigMap, int& nextId) {
    vector<int> parent(n + 1, 0), order;
    order.reserve(n);
    vector<int> stack = {1};
    parent[1] = -1;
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

    vector<vector<int>> childCodes(n + 1);
    vector<int> height(n + 1, 0), nodeCode(n + 1, 0);
    for (int idx = n - 1; idx >= 0; idx--) {
        int u = order[idx];
        auto& codes = childCodes[u];
        sort(codes.begin(), codes.end());
        vector<int> sig;
        sig.reserve(codes.size() + 1);
        sig.push_back(height[u]);
        sig.insert(sig.end(), codes.begin(), codes.end());
        auto it = sigMap.find(sig);
        int id;
        if (it == sigMap.end()) {
            id = nextId++;
            sigMap.emplace(move(sig), id);
        } else {
            id = it->second;
        }
        nodeCode[u] = id;
        int p = parent[u];
        if (p > 0) {
            childCodes[p].push_back(id);
            height[p] = max(height[p], height[u] + 1);
        }
    }
    return nodeCode[1];
}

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
        map<vector<int>, int> sigMap;
        int nextId = 0;
        int code1 = rootCode(adj1, n, sigMap, nextId);
        int code2 = rootCode(adj2, n, sigMap, nextId);
        cout << (code1 == code2 ? "YES\n" : "NO\n");
    }
}
```
