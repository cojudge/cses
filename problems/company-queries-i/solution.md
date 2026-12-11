## Approach

Precompute binary lifting ancestors: `up[v][j]` is the employee `2^j` levels above `v`, built from `up[v][0]` (the direct boss) by composing jumps. A query for the boss `k` levels above `x` follows the jumps for the set bits of `k`; there are only O(log n) of them, so each query is logarithmic instead of climbing one boss at a time — essential on a chain-shaped hierarchy. Reaching above the general director yields the sentinel `0`, reported as `-1`.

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
    for (int v = 1; v <= n; v++) up[v].fill(0);

    // Record each employee's direct boss with an iterative stack walk
    // from the general director (no recursion on deep hierarchies).
    vector<int> stack = {1};
    while (!stack.empty()) {
        int u = stack.back();
        stack.pop_back();
        for (int child : children[u]) {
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

    while (q--) {
        int x, k;
        cin >> x >> k;
        int node = x;
        // Jump up by the set bits of k, largest power of two first is not
        // required; consuming bits from low to high uses each 2^j ancestor.
        for (int j = 0; j < LOG && node != 0; j++) {
            if (k & (1 << j)) node = up[node][j];
        }
        cout << (node == 0 ? -1 : node) << '\n';
    }
}
```
