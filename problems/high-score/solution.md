## Approach

This is a longest-path problem, which Bellman–Ford handles directly by maximising instead of minimising. After `n − 1` rounds of relaxing every tunnel, `best[v]` is the best score of any simple path; if some room still improves in round `n`, it is fed by a positive cycle. Such a room makes the answer unbounded only if it is reachable from room 1 and can still reach room `n`; precompute both with a DFS on the graph and on its reverse. A positive cycle elsewhere (unreachable, or a dead end) must be ignored. Scores reach about 2.5·10^12 in absolute value, so use 64-bit integers.

## Complexity Analysis

- **Time Complexity:** O(n·m)
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

// Marks every room reachable from `source` following the given adjacency list.
vector<bool> reachable(const vector<vector<int>> &adj, int source) {
    vector<bool> seen(adj.size(), false);
    vector<int> stack = {source};
    seen[source] = true;
    while (!stack.empty()) {
        int v = stack.back();
        stack.pop_back();
        for (int u : adj[v])
            if (!seen[u]) { seen[u] = true; stack.push_back(u); }
    }
    return seen;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> from(m), to(m);
    vector<long long> score(m);
    vector<vector<int>> forward(n + 1), backward(n + 1);
    for (int i = 0; i < m; i++) {
        cin >> from[i] >> to[i] >> score[i];
        forward[from[i]].push_back(to[i]);
        backward[to[i]].push_back(from[i]);
    }
    vector<bool> fromStart = reachable(forward, 1);
    vector<bool> toEnd = reachable(backward, n);

    // Bellman-Ford maximising the score. After n-1 rounds all simple paths are covered;
    // an improvement in round n means a positive cycle feeds that room.
    const long long UNREACHED = LLONG_MIN;
    vector<long long> best(n + 1, UNREACHED);
    best[1] = 0;
    for (int round = 1; round <= n; round++) {
        for (int i = 0; i < m; i++) {
            if (best[from[i]] == UNREACHED) continue;
            long long candidate = best[from[i]] + score[i];
            if (candidate > best[to[i]]) {
                best[to[i]] = candidate;
                // Only a cycle that lies on some 1 -> n walk makes the answer unbounded.
                if (round == n && fromStart[to[i]] && toEnd[to[i]]) {
                    cout << -1 << '\n';
                    return 0;
                }
            }
        }
    }
    cout << best[n] << '\n';
}
```
