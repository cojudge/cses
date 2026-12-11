## Approach

First contract strongly connected components: nodes in the same component reach each other, and the condensation is a DAG, so a query becomes "does component `A` reach component `B`?" In a DAG, the set reached from `A` is `A` itself plus the union of the sets of its successors, computable in reverse topological order with bitsets. Storing a full bitset per component would need `n²` bits (over 300 MB). So handle the target components in blocks of `B` (here 512). For one block, keep a `B`-bit set per component, recompute all of them with one sweep over the DAG, and answer every query whose target lies in this block. That costs `(n/B)` sweeps of O((n + m) · B / 64) word operations, about 10^8 simple operations in total, with only O(n · B) bits of memory.

## Complexity Analysis

- **Time Complexity:** O((n + m) · n / 64 + q)
- **Space Complexity:** O(n · B / 64 + m + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

const int BLOCK = 512;  // target components handled per sweep

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<int>> graph(n + 1), reverseGraph(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        graph[a].push_back(b);
        reverseGraph[b].push_back(a);
    }

    // Kosaraju (iterative): finishing order, then components in topological order.
    vector<int> order;
    vector<char> seen(n + 1, 0);
    for (int s = 1; s <= n; s++) {
        if (seen[s]) continue;
        seen[s] = 1;
        vector<pair<int, size_t>> stack = {{s, 0}};
        while (!stack.empty()) {
            auto &[v, i] = stack.back();
            if (i < graph[v].size()) {
                int u = graph[v][i++];
                if (!seen[u]) {
                    seen[u] = 1;
                    stack.push_back({u, 0});
                }
            } else {
                order.push_back(v);
                stack.pop_back();
            }
        }
    }
    vector<int> comp(n + 1, -1);
    int comps = 0;
    for (int k = n - 1; k >= 0; k--) {
        int s = order[k];
        if (comp[s] >= 0) continue;
        vector<int> stack = {s};
        comp[s] = comps;
        while (!stack.empty()) {
            int v = stack.back();
            stack.pop_back();
            for (int u : reverseGraph[v])
                if (comp[u] < 0) {
                    comp[u] = comps;
                    stack.push_back(u);
                }
        }
        comps++;  // components are numbered in topological order: edges go to larger ids
    }
    vector<vector<int>> dag(comps);
    for (int v = 1; v <= n; v++)
        for (int u : graph[v])
            if (comp[u] != comp[v]) dag[comp[v]].push_back(comp[u]);

    vector<int> qa(q), qb(q);
    vector<vector<int>> queriesOfBlock((comps + BLOCK - 1) / BLOCK);
    for (int i = 0; i < q; i++) {
        int a, b;
        cin >> a >> b;
        qa[i] = comp[a];
        qb[i] = comp[b];
        queriesOfBlock[qb[i] / BLOCK].push_back(i);
    }

    // For each block of BLOCK target components, compute for every component which of them it
    // reaches: process components in reverse topological order and OR the successors' sets.
    vector<bool> answer(q);
    vector<bitset<BLOCK>> reach(comps);
    for (size_t block = 0; block < queriesOfBlock.size(); block++) {
        if (queriesOfBlock[block].empty()) continue;
        int first = block * BLOCK;
        for (int c = comps - 1; c >= 0; c--) {
            reach[c].reset();
            if (c >= first && c < first + BLOCK) reach[c][c - first] = 1;  // reaches itself
            for (int d : dag[c]) reach[c] |= reach[d];
        }
        for (int i : queriesOfBlock[block]) answer[i] = reach[qa[i]][qb[i] - first];
    }
    for (int i = 0; i < q; i++) cout << (answer[i] ? "YES" : "NO") << '\n';
}
```
