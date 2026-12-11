## Approach

Let `paths[r][c]` be the number of trap-free right/down paths from the start to square `(r, c)`. A trap has 0 paths. Otherwise a path arrives from above or from the left, so `paths[r][c] = paths[r-1][c] + paths[r][c-1]` (missing neighbours count as 0), with `paths[0][0] = 1` unless the start is a trap. The answer is `paths[n-1][n-1]` modulo 10^9+7.

## Complexity Analysis

- **Time Complexity:** O(n^2)
- **Space Complexity:** O(n^2)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const int MOD = 1'000'000'007;
    int n;
    cin >> n;
    vector<string> grid(n);
    for (auto& row : grid) cin >> row;

    vector<vector<int>> paths(n, vector<int>(n, 0));
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            if (grid[r][c] == '*') continue;  // trap: zero paths
            if (r == 0 && c == 0) {
                paths[r][c] = 1;
                continue;
            }
            int fromAbove = r > 0 ? paths[r - 1][c] : 0;
            int fromLeft = c > 0 ? paths[r][c - 1] : 0;
            paths[r][c] = (fromAbove + fromLeft) % MOD;
        }
    }
    cout << paths[n - 1][n - 1] << '\n';
}
```
