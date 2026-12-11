## Approach

If a walk of length `L` goes from `a` to `b`, then walks of length `L + 2, L + 4, …` also exist: step back and forth along any edge at the end. So the answer is `YES` exactly when `x` is at least the length of the shortest walk from `a` to `b` whose length has the same parity as `x`. These shortest walks come from a BFS over the states `(node, parity of the steps taken)`: each edge `u–v` connects `(u, p)` with `(v, 1 − p)`. A state is unreachable when the graph is bipartite and the parity does not match the colours. Group the queries by their source and run one BFS of size O(n + m) per distinct source. With at most `n` sources this is at most `2500 · 15000` steps, and it needs only O(n) memory.

## Complexity Analysis

- **Time Complexity:** O(n · (n + m) + q)
- **Space Complexity:** O(n + m + q)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m, q;
    cin >> n >> m >> q;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }

    struct Query { int target; long long steps; int index; };
    vector<vector<Query>> bySource(n + 1);
    for (int i = 0; i < q; i++) {
        int a, b;
        long long x;
        cin >> a >> b >> x;
        bySource[a].push_back({b, x, i});
    }

    vector<char> answer(q, 0);
    // shortest[2 * v + p] = shortest walk from the source to v with length parity p (-1 if none)
    vector<int> shortest(2 * (n + 1));
    for (int source = 1; source <= n; source++) {
        if (bySource[source].empty()) continue;
        fill(shortest.begin(), shortest.end(), -1);
        queue<int> bfs;
        shortest[2 * source] = 0;
        bfs.push(2 * source);
        while (!bfs.empty()) {
            int state = bfs.front();
            bfs.pop();
            int node = state / 2, parity = state % 2;
            for (int next : adj[node]) {
                int nextState = 2 * next + (1 - parity);
                if (shortest[nextState] < 0) {
                    shortest[nextState] = shortest[state] + 1;
                    bfs.push(nextState);
                }
            }
        }
        // A walk can always be lengthened by 2 (go back and forth on an edge).
        for (const Query& query : bySource[source]) {
            int best = shortest[2 * query.target + query.steps % 2];
            answer[query.index] = best >= 0 && best <= query.steps;
        }
    }

    string out;
    for (int i = 0; i < q; i++) out += answer[i] ? "YES\n" : "NO\n";
    cout << out;
}
```
