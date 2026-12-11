## Approach

This is a minimum-weight perfect matching (assignment problem) on a complete bipartite graph, solved by the Hungarian algorithm in `O(n^3)`. Row and column potentials `u` and `v` keep all reduced costs `c[i][j] - u[i] - v[j]` nonnegative, with equality on matched and tight edges. Employees are inserted one at a time: an alternating tree of tight edges is grown from the new employee until a free task is reached (each expansion adjusts potentials by the minimum slack `delta`), and the matching is flipped along the tree path. The resulting assignment is optimal by complementary slackness, and its cost is output together with the assignment itself.

## Complexity Analysis

- **Time Complexity:** O(n^3)
- **Space Complexity:** O(n^2)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;
    vector<vector<long long>> cost(n + 1, vector<long long>(n + 1));
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) cin >> cost[i][j];
    }

    // Hungarian algorithm with potentials u (employees) and v (tasks).
    // p[j] is the employee currently matched to task j (0 = free task);
    // way[j] records the alternating-tree parent of column j. Each outer
    // iteration assigns one more employee by growing an alternating tree
    // of tight edges until a free task is reached, then flipping the
    // matching along the tree path.
    const long long INF = (long long)4e14;
    vector<long long> u(n + 1, 0), v(n + 1, 0);
    vector<int> p(n + 1, 0), way(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        p[0] = i;
        int j0 = 0;
        vector<long long> minv(n + 1, INF);
        vector<char> used(n + 1, false);
        do {
            used[j0] = true;
            int i0 = p[j0];
            long long delta = INF;
            int j1 = -1;
            for (int j = 1; j <= n; j++) {
                if (used[j]) continue;
                long long cur = cost[i0][j] - u[i0] - v[j];
                if (cur < minv[j]) {
                    minv[j] = cur;
                    way[j] = j0;
                }
                if (minv[j] < delta) {
                    delta = minv[j];
                    j1 = j;
                }
            }
            for (int j = 0; j <= n; j++) {
                if (used[j]) {
                    u[p[j]] += delta;
                    v[j] -= delta;
                } else {
                    minv[j] -= delta;
                }
            }
            j0 = j1;
        } while (p[j0] != 0);
        do {
            int j1 = way[j0];
            p[j0] = p[j1];
            j0 = j1;
        } while (j0 != 0);
    }

    vector<int> assigned(n + 1, 0);
    for (int j = 1; j <= n; j++) {
        if (p[j] != 0) assigned[p[j]] = j;
    }
    long long total = 0;
    for (int i = 1; i <= n; i++) total += cost[i][assigned[i]];
    cout << total << '\n';
    for (int i = 1; i <= n; i++) cout << i << ' ' << assigned[i] << '\n';
}
```
