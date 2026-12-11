#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> coin(n + 1);
    for (int i = 1; i <= n; i++) cin >> coin[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // 1) The coin subtree T: repeatedly delete leaves without a coin.
    vector<int> degree(n + 1);
    vector<bool> inT(n + 1, true);
    vector<int> leaves;
    for (int v = 1; v <= n; v++) {
        degree[v] = adj[v].size();
        if (degree[v] <= 1 && !coin[v]) leaves.push_back(v);
    }
    int sizeT = n;
    while (!leaves.empty()) {
        int v = leaves.back();
        leaves.pop_back();
        if (!inT[v] || sizeT == 1) continue;
        inT[v] = false;
        sizeT--;
        for (int u : adj[v])
            if (inT[u] && --degree[u] == 1 && !coin[u]) leaves.push_back(u);
    }
    long long edgesT = sizeT - 1;

    // 2) Multi-source BFS from T: where each node joins T and how far away it is.
    vector<int> attach(n + 1, 0), distT(n + 1, -1);
    queue<int> bfs;
    for (int v = 1; v <= n; v++)
        if (inT[v]) {
            attach[v] = v;
            distT[v] = 0;
            bfs.push(v);
        }
    while (!bfs.empty()) {
        int v = bfs.front();
        bfs.pop();
        for (int u : adj[v])
            if (distT[u] < 0) {
                distT[u] = distT[v] + 1;
                attach[u] = attach[v];
                bfs.push(u);
            }
    }

    // 3) LCA by Euler tour + sparse table (iterative DFS from node 1).
    vector<int> depth(n + 1, 0), first(n + 1), euler;
    vector<size_t> nextEdge(n + 1, 0);
    vector<int> parent(n + 1, 0), stack = {1};
    first[1] = 0;
    euler.push_back(1);
    while (!stack.empty()) {
        int v = stack.back();
        if (nextEdge[v] < adj[v].size()) {
            int u = adj[v][nextEdge[v]++];
            if (u == parent[v]) continue;
            parent[u] = v;
            depth[u] = depth[v] + 1;
            first[u] = euler.size();
            euler.push_back(u);
            stack.push_back(u);
        } else {
            stack.pop_back();
            if (!stack.empty()) euler.push_back(stack.back());
        }
    }
    int m = euler.size(), levels = 1;
    while ((1 << levels) <= m) levels++;
    vector<vector<int>> shallowest(levels, euler);
    auto better = [&](int a, int b) { return depth[a] < depth[b] ? a : b; };
    for (int j = 1; j < levels; j++)
        for (int i = 0; i + (1 << j) <= m; i++)
            shallowest[j][i] = better(shallowest[j - 1][i], shallowest[j - 1][i + (1 << (j - 1))]);
    auto distance = [&](int a, int b) {
        int l = min(first[a], first[b]), r = max(first[a], first[b]) + 1;
        int j = 31 - __builtin_clz(r - l);
        int lca = better(shallowest[j][l], shallowest[j][r - (1 << j)]);
        return (long long)depth[a] + depth[b] - 2LL * depth[lca];
    };

    // 4) Answer = 2 * |edges of the subtree spanning T, a and b| - dist(a, b).
    while (q--) {
        int a, b;
        cin >> a >> b;
        long long ab = distance(a, b), spanning;
        if (attach[a] != attach[b]) {
            spanning = edgesT + distT[a] + distT[b];  // two disjoint branches hanging off T
        } else {
            // a and b hang off the same node p: the branches form the tree spanned by a, b and p
            spanning = edgesT + (distT[a] + distT[b] + ab) / 2;
        }
        cout << 2 * spanning - ab << '\n';
    }
}
