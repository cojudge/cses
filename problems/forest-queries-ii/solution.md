## Approach

A static prefix-sum table would need O(n²) work per toggle. A two-dimensional Fenwick tree supports both operations in O(log² n): a toggle adds `+1` or `−1` at one cell (depending on whether a tree is planted or cut, so keep the grid itself to know which), and the number of trees in rows `1..y`, columns `1..x` is a nested prefix query. A rectangle is four such prefix counts combined by inclusion–exclusion. Building the tree by `n²` point insertions costs O(n² log² n), which is fine for `n = 1000` in C++.

## Complexity Analysis

- **Time Complexity:** O(n² log² n + q log² n)
- **Space Complexity:** O(n²)

## Implementation

```cpp
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> fenwick;

void add(int row, int col, int delta) {
    for (int i = row; i <= n; i += i & -i)
        for (int j = col; j <= n; j += j & -j) fenwick[i][j] += delta;
}

// Number of trees in rows 1..row and columns 1..col.
int prefix(int row, int col) {
    int total = 0;
    for (int i = row; i > 0; i -= i & -i)
        for (int j = col; j > 0; j -= j & -j) total += fenwick[i][j];
    return total;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    vector<string> grid(n + 1);
    fenwick.assign(n + 1, vector<int>(n + 1, 0));
    for (int r = 1; r <= n; r++) {
        cin >> grid[r];
        grid[r] = " " + grid[r];  // 1-based columns
        for (int c = 1; c <= n; c++)
            if (grid[r][c] == '*') add(r, c, 1);
    }
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int y, x;
            cin >> y >> x;
            bool hadTree = grid[y][x] == '*';
            grid[y][x] = hadTree ? '.' : '*';
            add(y, x, hadTree ? -1 : 1);
        } else {
            int y1, x1, y2, x2;
            cin >> y1 >> x1 >> y2 >> x2;
            // inclusion-exclusion on four prefix rectangles
            cout << prefix(y2, x2) - prefix(y1 - 1, x2) - prefix(y2, x1 - 1) + prefix(y1 - 1, x1 - 1) << '\n';
        }
    }
}
```
