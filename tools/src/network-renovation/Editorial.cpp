#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    // Leaves in DFS preorder: this is the circular order of leaves
    // around the tree. Pair leaf i with leaf i + L/2 (indices modulo L)
    // for i = 0 .. ceil(L/2) - 1. Every tree edge splits the leaves into
    // a contiguous arc and its complement, and no such arc is a union of
    // these pairs, so some added edge's tree path covers the edge and
    // every added edge lies on the cycle of its own tree path: the
    // augmented network is bridgeless. The count ceil(L/2) is optimal
    // because each leaf edge needs an added path starting at its leaf.
    vector<int> parent(n + 1, 0), leaves;
    vector<int> stack = {1};
    parent[1] = -1;
    while (!stack.empty()) {
        int u = stack.back();
        stack.pop_back();
        if ((int)adj[u].size() == 1) leaves.push_back(u);
        for (int i = (int)adj[u].size() - 1; i >= 0; i--) {
            int v = adj[u][i];
            if (v != parent[u]) {
                parent[v] = u;
                stack.push_back(v);
            }
        }
    }
    if (n == 1) leaves.push_back(1);

    int L = (int)leaves.size();
    int k = (L + 1) / 2;
    cout << k << '\n';
    for (int i = 0; i < k; i++) {
        cout << leaves[i] << ' ' << leaves[(i + L / 2) % L] << '\n';
    }
}
