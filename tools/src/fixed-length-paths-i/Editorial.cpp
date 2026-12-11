#include <bits/stdc++.h>
using namespace std;

int n, k;
vector<vector<int>> adj;
vector<bool> removed;
vector<int> subtreeSize, parentOf;

// BFS over the current component starting at `start`, never entering `blocked`.
// Returns the visited nodes in BFS order and fills parentOf and (optionally) depths.
vector<int> componentBfs(int start, int blocked, vector<int>* depthOut = nullptr) {
    vector<int> order{start};
    parentOf[start] = blocked;
    if (depthOut) depthOut->assign(1, 1);  // the subtree root is at depth 1 from the centroid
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

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> n >> k;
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

    long long answer = 0;
    vector<long long> depthCount(n + 2, 0);  // nodes at each depth in already processed subtrees
    vector<int> pending{1};                   // one node of every component still to decompose
    while (!pending.empty()) {
        int root = pending.back();
        pending.pop_back();
        int centroid = findCentroid(root);

        depthCount[0] = 1;  // the centroid itself
        int maxDepth = 0;
        for (int child : adj[centroid]) {
            if (removed[child]) continue;
            vector<int> depth;
            componentBfs(child, centroid, &depth);
            // First pair with earlier subtrees, then add this subtree's depths.
            for (int d : depth)
                if (d <= k && k - d <= maxDepth) answer += depthCount[k - d];
            for (int d : depth) {
                depthCount[d]++;
                maxDepth = max(maxDepth, d);
            }
        }
        fill(depthCount.begin(), depthCount.begin() + maxDepth + 1, 0);

        removed[centroid] = true;
        for (int child : adj[centroid])
            if (!removed[child]) pending.push_back(child);
    }
    cout << answer << '\n';
}
