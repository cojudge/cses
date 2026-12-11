## Approach

The shortest cycle through a given edge `(u, v)` is one plus the shortest `u`-to-`v` path that does not use the edge itself, so the girth is the minimum of these quantities over all edges. For each edge, a BFS from `u` in the graph with that edge removed finds the shortest alternative path; BFS layers are explored in increasing distance, so the first time `v` is reached the cycle through this edge is as short as possible. The search stops early when the BFS depth can no longer beat the best cycle found so far, and stops entirely at girth 3. With `n ≤ 2500` and `m ≤ 5000` this per-edge BFS is easily fast enough.

## Complexity Analysis

- **Time Complexity:** O(m · (n + m)) worst case, with early pruning
- **Space Complexity:** O(n + m)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    if (!(cin >> n >> m)) return 0;
    vector<vector<pair<int, int>>> adj(n + 1);  // (to, edge id)
    vector<int> eu(m), ev(m);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        eu[i] = a;
        ev[i] = b;
        adj[a].push_back({b, i});
        adj[b].push_back({a, i});
    }

    const int INF = 1e9;
    int answer = INF;
    vector<int> dist(n + 1), queue(n);
    for (int eid = 0; eid < m; eid++) {
        int src = eu[eid], dst = ev[eid];
        if (src == dst) {  // self-loop is a cycle of length 1
            answer = min(answer, 1);
            continue;
        }
        fill(dist.begin(), dist.end(), -1);
        int qh = 0, qt = 0;
        dist[src] = 0;
        queue[qt++] = src;
        while (qh < qt) {
            int u = queue[qh++];
            // Any cycle through this edge found from now on has length
            // at least dist[u] + 2; prune if it cannot improve the best.
            if (dist[u] + 2 >= answer) break;
            for (auto [v, id] : adj[u]) {
                if (id == eid || dist[v] != -1) continue;
                dist[v] = dist[u] + 1;
                if (v == dst) {
                    answer = min(answer, dist[v] + 1);
                    qh = qt;  // BFS: first arrival is shortest for this edge
                    break;
                }
                queue[qt++] = v;
            }
        }
        if (answer == 3) break;  // cannot do better in a simple graph with distinct endpoints
    }

    cout << (answer == INF ? -1 : answer) << '\n';
}
```
