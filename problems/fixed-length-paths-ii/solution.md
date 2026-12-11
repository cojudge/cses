## Approach

Let `F(L)` be the number of paths with at most `L` edges; the answer is `F(k2) − F(k1 − 1)`. Compute both with centroid decomposition. A path either passes through the current centroid `c` or lies inside one part after removing `c`, so count the paths through `c`, then remove it and repeat (a work stack replaces recursion). With `count[d]` the number of nodes at depth `d` from `c`, prefix sums give the number of ordered node pairs with depth sum `≤ L` in time linear in the maximum depth. Take this for the whole component, subtract the same quantity for each subtree of `c` (those pairs do not form a path through `c`), and subtract the centroid paired with itself. What remains counts every path through `c` exactly twice. Every array is bounded by its component's size, and each node lies in O(log n) components. The answer can reach about `n²/2`, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> adj;
vector<bool> removed;
vector<int> subtreeSize, parentOf;

// BFS over the current component from `start`, never entering `blocked`.
vector<int> componentBfs(int start, int blocked, vector<int>* depthOut = nullptr) {
    vector<int> order{start};
    parentOf[start] = blocked;
    if (depthOut) depthOut->assign(1, 1);
    for (size_t i = 0; i < order.size(); i++) {
        int v = order[i];
        for (int u : adj[v]) {
            if (u == parentOf[v] || removed[u]) continue;
            parentOf[u] = v;
            order.push_back(u);
            if (depthOut) depthOut->push_back((*depthOut)[i] + 1);
        }
    }
    return order;
}

int findCentroid(int root) {
    vector<int> order = componentBfs(root, 0);
    for (int i = (int)order.size() - 1; i >= 0; i--) {
        int v = order[i];
        subtreeSize[v] = 1;
        for (int u : adj[v])
            if (u != parentOf[v] && !removed[u]) subtreeSize[v] += subtreeSize[u];
    }
    int total = order.size(), centroid = root;
    while (true) {
        int heavier = -1;
        for (int u : adj[centroid])
            if (u != parentOf[centroid] && !removed[u] && 2 * subtreeSize[u] > total) heavier = u;
        if (heavier < 0) return centroid;
        centroid = heavier;
    }
}

// Ordered pairs (x, y), x == y allowed, with depth(x) + depth(y) <= limit,
// given count[d] = number of nodes at depth d.
long long pairsWithinLimit(const vector<long long>& count, long long limit) {
    if (limit < 0) return 0;
    int maxDepth = (int)count.size() - 1;
    vector<long long> prefix(count.size());
    partial_sum(count.begin(), count.end(), prefix.begin());
    long long pairs = 0;
    for (int d = 0; d <= maxDepth && d <= limit; d++)
        pairs += count[d] * prefix[min<long long>(limit - d, maxDepth)];
    return pairs;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    long long k1, k2;
    cin >> n >> k1 >> k2;
    adj.assign(n + 1, {});
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    removed.assign(n + 1, false);
    subtreeSize.assign(n + 1, 0);
    parentOf.assign(n + 1, 0);

    // Paths through a centroid with length <= L, counted twice (once per direction):
    // all pairs in the component minus pairs inside one subtree minus the centroid with itself.
    long long answer = 0;
    vector<int> pending{1};
    while (!pending.empty()) {
        int root = pending.back();
        pending.pop_back();
        int centroid = findCentroid(root);

        vector<long long> componentCount{1};  // depth 0: the centroid
        long long doubledAtMostK2 = -1, doubledAtMostK1Minus1 = -1;
        for (int child : adj[centroid]) {
            if (removed[child]) continue;
            vector<int> depth;
            componentBfs(child, centroid, &depth);
            vector<long long> subtreeCount(depth.back() + 1, 0);  // BFS: last depth is the largest
            for (int d : depth) subtreeCount[d]++;
            doubledAtMostK2 -= pairsWithinLimit(subtreeCount, k2);
            doubledAtMostK1Minus1 -= pairsWithinLimit(subtreeCount, k1 - 1);
            if (componentCount.size() < subtreeCount.size()) componentCount.resize(subtreeCount.size(), 0);
            for (size_t d = 0; d < subtreeCount.size(); d++) componentCount[d] += subtreeCount[d];
        }
        doubledAtMostK2 += pairsWithinLimit(componentCount, k2);
        doubledAtMostK1Minus1 += pairsWithinLimit(componentCount, k1 - 1);
        answer += (doubledAtMostK2 - doubledAtMostK1Minus1) / 2;

        removed[centroid] = true;
        for (int child : adj[centroid])
            if (!removed[child]) pending.push_back(child);
    }
    cout << answer << '\n';
}
```
