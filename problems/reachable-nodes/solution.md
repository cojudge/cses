## Approach

Process the DAG in reverse topological order (Kahn's algorithm): when a node is handled, all its successors already have their reachable sets computed, and its own set is itself plus the union of the successors' sets. Reachable sets are stored as bitsets of `n` bits, so merging a successor is a word-by-word OR. A bitset is kept only while an unprocessed predecessor still needs it — a remaining-predecessor counter frees each bitset once its last predecessor has merged it, which keeps memory proportional to the live frontier rather than all sets at once. The answer for a node is the popcount of its bitset.

## Complexity Analysis

- **Time Complexity:** O(n + m · n / 64)
- **Space Complexity:** O(n^2 / 64) worst case for live bitsets

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
    }
    // Deduplicate successors so predecessor counts below are exact.
    for (int u = 1; u <= n; u++) {
        auto& out = adj[u];
        sort(out.begin(), out.end());
        out.erase(unique(out.begin(), out.end()), out.end());
    }

    vector<int> indeg(n + 1, 0);
    for (int u = 1; u <= n; u++) {
        for (int v : adj[u]) indeg[v]++;
    }
    vector<int> predRemaining = indeg;

    // Kahn topological order with an iterative queue.
    vector<int> order;
    order.reserve(n);
    vector<int> queue;
    for (int i = 1; i <= n; i++) {
        if (indeg[i] == 0) queue.push_back(i);
    }
    for (size_t qh = 0; qh < queue.size(); qh++) {
        int u = queue[qh];
        order.push_back(u);
        for (int v : adj[u]) {
            if (--indeg[v] == 0) queue.push_back(v);
        }
    }

    // Reverse topological sweep: the reachable set of u is {u} united
    // with the reachable sets of its successors. Bitsets are kept only
    // while some predecessor still needs them; each is freed after its
    // last predecessor merges it.
    int words = (n + 63) / 64;
    vector<vector<unsigned long long>> bits(n + 1);
    vector<int> answer(n + 1, 0);
    for (int idx = n - 1; idx >= 0; idx--) {
        int u = order[idx];
        vector<unsigned long long> own(words, 0ULL);
        own[(u - 1) >> 6] |= 1ULL << ((u - 1) & 63);
        for (int v : adj[u]) {
            const auto& bv = bits[v];
            for (int w = 0; w < words; w++) own[w] |= bv[w];
            if (--predRemaining[v] == 0) {
                vector<unsigned long long>().swap(bits[v]);
            }
        }
        int cnt = 0;
        for (auto w : own) cnt += __builtin_popcountll(w);
        answer[u] = cnt;
        if (predRemaining[u] > 0) bits[u] = move(own);
    }

    for (int i = 1; i <= n; i++) {
        if (i > 1) cout << ' ';
        cout << answer[i];
    }
    cout << '\n';
}
```
