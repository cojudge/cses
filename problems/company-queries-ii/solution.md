## Approach

Precompute binary lifting ancestors `up[v][j]` (the employee `2^j` levels above `v`) and depths with one iterative walk from the general director. To find the lowest common boss of `a` and `b`, first lift the deeper employee up to the other's depth. If they now coincide, that employee is the answer; otherwise lift both together by the largest jumps that keep their ancestors different, leaving them just below the lowest common boss, whose direct-boss jump finishes the query.

## Complexity Analysis

- **Time Complexity:** O((n + q) log n)
- **Space Complexity:** O(n log n)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<vector<int>> children(n + 1);
    for (int employee = 2; employee <= n; employee++) {
        int boss;
        cin >> boss;
        children[boss].push_back(employee);
    }

    // up[v][j] = ancestor of v that is 2^j levels higher (0 = none).
    // 2^18 > 2*10^5, so 19 levels cover every possible jump.
    const int LOG = 19;
    vector<array<int, 19>> up(n + 1);
    vector<int> depth(n + 1, 0);
    for (int v = 1; v <= n; v++) up[v].fill(0);

    // Iterative walk from the general director setting depths and direct
    // bosses (no recursion on a chain-shaped hierarchy).
    vector<int> stack = {1};
    while (!stack.empty()) {
        int u = stack.back();
        stack.pop_back();
        for (int child : children[u]) {
            depth[child] = depth[u] + 1;
            up[child][0] = u;
            stack.push_back(child);
        }
    }
    for (int j = 1; j < LOG; j++) {
        for (int v = 1; v <= n; v++) {
            int mid = up[v][j - 1];
            up[v][j] = (mid == 0) ? 0 : up[mid][j - 1];
        }
    }

    auto jumpUp = [&](int node, int steps) {
        for (int j = 0; j < LOG; j++) {
            if (steps & (1 << j)) node = up[node][j];
        }
        return node;
    };

    auto lca = [&](int a, int b) {
        if (depth[a] < depth[b]) swap(a, b);
        a = jumpUp(a, depth[a] - depth[b]);  // now depth[a] == depth[b]
        if (a == b) return a;
        // Lift both while their 2^j ancestors still differ; afterwards
        // they sit just below the lowest common boss.
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[a][j] != up[b][j]) {
                a = up[a][j];
                b = up[b][j];
            }
        }
        return up[a][0];
    };

    while (q--) {
        int a, b;
        cin >> a >> b;
        cout << lca(a, b) << '\n';
    }
}
```
