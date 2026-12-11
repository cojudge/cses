## Approach

Build a two-dimensional prefix sum where `pref[i][j]` counts the trees in the rectangle from `(1,1)` to `(i,j)`, combining the cell itself with the prefixes above and to the left and correcting for the doubly counted corner. A query rectangle is then answered with inclusion-exclusion over its four corners in O(1).

## Complexity Analysis

- **Time Complexity:** O(n^2 + q)
- **Space Complexity:** O(n^2)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;

    // pref[i][j] = number of trees in rows 1..i and columns 1..j.
    vector<vector<int>> pref(n + 1, vector<int>(n + 1, 0));
    string row;
    for (int i = 1; i <= n; i++) {
        cin >> row;
        for (int j = 1; j <= n; j++) {
            int tree = (row[j - 1] == '*') ? 1 : 0;
            pref[i][j] = tree + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
        }
    }

    while (q--) {
        int y1, x1, y2, x2;
        cin >> y1 >> x1 >> y2 >> x2;
        // Inclusion-exclusion: the part above and the part to the left are
        // subtracted, and their overlap (subtracted twice) is added back.
        int ans = pref[y2][x2] - pref[y1 - 1][x2]
                - pref[y2][x1 - 1] + pref[y1 - 1][x1 - 1];
        cout << ans << '\n';
    }
}
```
